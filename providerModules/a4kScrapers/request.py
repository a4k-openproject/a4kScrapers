# -*- coding: utf-8 -*-

import threading
import time
import traceback
import sys
import re
import os
import json
import requests

from collections import OrderedDict
from . import source_utils
from .source_utils import tools
from .third_party.cloudscraper import cloudscraper
from .common_types import UrlParts
from .utils import database, cache_get, cache_save
from requests.compat import urlparse, urlunparse

_head_checks = {}

def _request_cache_save(key, cache):
    data = cache = OrderedDict(sorted(cache.items()))
    cache_save(key, data)

def _update_request_options(request_options):
    domain = _get_domain(request_options['url'])
    headers = cache_get(domain)
    if not headers:
        headers = {}
    headers['X-Domain'] = domain
    request_options.setdefault('headers', {})
    request_options['headers'].update(headers)

def _save_cf_cookies(cfscrape, response):
    cookies = ''

    set_cookie = response.headers.get('Set-Cookie', '')
    cf_cookies = re.findall(r'(PHPSESSID|__cf.*?|cf.*?)=(.*?);', set_cookie)
    cookies_dict = {key: value for (key, value) in cf_cookies}

    cf_cookies = re.findall(r'(PHPSESSID|__cf.*?|cf.*?)=(.*?);', response.request.headers.get('Cookie', ''))
    original_cookies = {key: value for (key, value) in cf_cookies}

    for key in original_cookies.keys():
            if cookies_dict.get(key, None) is None:
                cookies_dict[key] = original_cookies[key]

    try:
        cf_cookies = cfscrape.cookies.items()
        for (key, value) in cf_cookies:
            cookies_dict[key] = value
    except: pass

    cookies_dict = OrderedDict(sorted(cookies_dict.items()))
    for key in cookies_dict.keys():
        cookies += '%s=%s; ' % (key, cookies_dict[key])

    cookies = cookies.strip()
    if cookies == '':
        return

    headers = {
        'User-Agent': response.request.headers['User-Agent'],
        'Cookie': cookies.strip()
    }

    cache_key = response.request.headers['X-Domain']
    _request_cache_save(cache_key, headers)

def _get(cfscrape, url, headers, timeout, allow_redirects, update_options_fn):
    request_options = {
        'method': 'GET',
        'url': url,
        'headers': headers,
        'timeout': timeout,
        'allow_redirects': allow_redirects,
    }

    if update_options_fn is not None:
        update_options_fn(request_options)

    return cfscrape.request(**request_options)

def _is_cloudflare_iuam_challenge(resp, allow_empty_body=False):
    try:
        return (
            resp.headers.get('Server', '').startswith('cloudflare')
            and resp.status_code in [429, 503]
            and (allow_empty_body or re.search(
                r'action="/.*?__cf_chl_jschl_tk__=\S+".*?name="jschl_vc"\svalue=.*?',
                resp.text,
                re.M | re.DOTALL
            ))
        )
    except AttributeError:
        pass

    return False

_browser_fetch = None

def set_browser_fetch(fn):
    """Lets a host that can run a real browser open pages behind a browser check (Cloudflare).

    fn(url, headers, timeout) -> (status_code, text, final_url), or None when it cannot. It is called from
    provider threads, so it must block for at most `timeout` seconds and be safe to call concurrently.
    It is only called after a GET answers with a browser check the built-in client cannot pass; a page
    that is still a check counts as None. Set once per process; set_browser_fetch(None) turns it off.
    Providers marked `browser_check = True` return nothing while no fetch is set.
    """
    global _browser_fetch
    _browser_fetch = fn

def browser_fetch_available():
    return _browser_fetch is not None

_BROWSER_FETCH_TIMEOUT = 15

def _is_browser_check(status_code, text):
    return status_code in (403, 429, 503) and any(m in (text or '') for m in ('Just a moment...', '_cf_chl_opt', 'cf-turnstile', 'challenge-platform'))

def _fetch_in_browser(url, headers):
    fn = _browser_fetch
    if fn is None:
        return None
    try:
        result = fn(url, headers, _BROWSER_FETCH_TIMEOUT)
    except Exception:
        tools.log('browser fetch failed: %s' % redact(url), 'notice')
        return None
    if not result:
        return None
    (status_code, text, final_url) = result
    if status_code >= 400 or _is_browser_check(status_code, text):
        return None
    response = requests.models.Response()
    response.status_code = status_code
    response._content = (text or '').encode('utf-8')
    response.encoding = 'utf-8'
    response.url = final_url or url
    return response

def _get_domain(url): 
    parsed_url = urlparse(url)
    scheme = parsed_url.scheme if parsed_url.scheme != '' else 'https'
    return "%s://%s" % (scheme, parsed_url.netloc)

_redact_re = re.compile(r'((?:premiumize|realdebrid|alldebrid)(?:=|%3D))(?:(?!%7C)[^|/?&])+|(/resolve/[^/]+/)[^/]+', re.I)

def redact(text):
    # debrid keys ride in provider urls (config params or resolve paths): mask them before logging
    return _redact_re.sub(lambda m: (m.group(1) or m.group(2)) + '***', str(text))

class _Unreachable(Exception):
    pass

# a domain that did not answer at all is skipped for this long, then checked again: a network blip does not
# blacklist a mirror for the rest of a long-lived process
_UNREACHABLE_SECONDS = 60

def _get_head_check(url):
    result = _head_checks.get(url, None)
    if isinstance(result, bool):
        return (url, result)
    elif isinstance(result, float):
        if time.time() - result < _UNREACHABLE_SECONDS:
            raise _Unreachable()
        return (url, None)
    elif result is not None:
        return _get_head_check(result)

    return (url, None)

class Request(object):
    def __init__(self, sequental=False, timeout=None, wait=1):
        self._request = source_utils.randomUserAgentRequests()
        self._cfscrape = cloudscraper.create_scraper(interpreter='native')
        self._sequental = sequental
        self._wait = wait
        self._should_wait = False
        self._lock = threading.Lock()
        self._timeout = 10
        if timeout is not None:
            self._timeout = timeout
        self.exc_msg = ''
        self.skip_head = False
        self.request_time = 99

    def _verify_response(self, response):
      if response.status_code >= 400:
          self.exc_msg = 'response status code %s' % response.status_code
          if response.status_code in [429, 503]:
            self.exc_msg = '%s (probably Cloudflare)' % self.exc_msg
          raise Exception()

    def _request_core(self, request, sequental = None, cf_retries=3):
        self.exc_msg = ''

        if sequental is None:
            sequental = self._sequental

        response_err = lambda: None
        response_err.status_code = 501

        try:
            response = None
            if sequental is False:
                self._request_start = time.time()
                response = request(None)
                self._request_end = time.time()
                self.request_time = round(self._request_end - self._request_start)

                response_err = response
                self._verify_response(response)

                return response

            with self._lock:
                if self._should_wait:
                    time.sleep(self._wait)
                self._should_wait = True
                self._request_start = time.time()
                response = request(_update_request_options)
                self._request_end = time.time()
                self.request_time = round(self._request_end - self._request_start)

            response_err = response
            self._verify_response(response)

            try:
                if self.exc_msg == '' and response.request.headers.get('X-Domain', None) is not None:
                    _save_cf_cookies(self._cfscrape, response)
            except: pass

            return response
        except:
            self._request_end = time.time()
            self.request_time = round(self._request_end - self._request_start)

            if self.exc_msg == '':
              exc = traceback.format_exc(limit=1)
              if 'PreemptiveCancellation' in exc:
                raise Exception("PreemptiveCancellation")

              if cf_retries <= 0:
                  return response_err

              if 'Detected the new Cloudflare challenge.' in exc and self.request_time < 2:
                  cf_retries -= 1
                  tools.log('cf_new_challenge_retry: %s' % redact(request.url), 'notice')
                  return self._request_core(request, sequental, cf_retries)
              elif 'Cloudflare' in exc or '!!Loop Protection!!' in exc:
                  self.exc_msg = 'failed Cloudflare protection'
              elif 'Max retries exceeded with url' in exc:
                  self.exc_msg = 'Max retries exceeded'
              elif 'ConnectTimeout' in exc or 'ReadTimeout' in exc:
                  self.exc_msg = 'request timed out'
              else:
                  self.exc_msg = 'failed - %s' % redact(exc)
            elif 'response status code 500' in self.exc_msg:
                  cf_retries -= 1
                  return self._request_core(request, sequental, cf_retries)

            tools.log(redact('%s %s' % (request.url, self.exc_msg)), 'notice')

            return response_err

    def _check_redirect(self, src, response):
        if response.status_code in [301, 302]:
            redirect_url = response.headers['Location']
            if not redirect_url.endswith('127.0.0.1') and not redirect_url.endswith('localhost') and response.url != redirect_url:
                dest = redirect_url
                src_clean = re.sub(r'https?://', '', src)
                dest_clean = re.sub(r'https?://', '', _get_domain(dest))
                if src_clean != dest_clean or 'https://' in dest:
                  dest
        return False

    def _head(self, url):
        global _head_checks

        if self.skip_head:
            return (url, 200)

        (url, head_check) = _get_head_check(url)
        if head_check:
            return (url, 200)
        elif head_check is False:
            return (url, 500)

        url = _get_domain(url)
        tools.log('HEAD: %s' % redact(url), 'debug')
        request = lambda _: self._request.head(url, timeout=2)
        request.url = url

        try:
            response = self._request_core(request, sequental=False)
            if response.status_code == 501 and self.exc_msg in ('Max retries exceeded', 'request timed out'):
                # no answer (no DNS, refused, timed out): find_url moves on to the next mirror. Raised, so the
                # database does not keep it; an HTTP error answer (a 403 wall) still counts as alive.
                _head_checks[url] = time.time()
                raise _Unreachable()
            if _is_cloudflare_iuam_challenge(response, allow_empty_body=True):
                response = lambda: None
                response.url = url
                response.status_code = 200

            if response.status_code >= 400:
                response = lambda: None
                response.url = url
                response.status_code = 200

        except _Unreachable:
            raise
        except:
            response = lambda: None
            response.url = url
            response.status_code = 200

        try:
            head_check_key = _get_domain(response.url)
        except:
            response.url = url
            head_check_key = _get_domain(url)

        redirect_url = self._check_redirect(head_check_key, response)
        if redirect_url:
            _head_checks[head_check_key] = redirect_url
            return self._head(redirect_url)

        _head_checks[head_check_key] = response.status_code == 200

        return (response.url, response.status_code)

    def head(self, url):
        try:
            return database.get(self._head, 12, url) or (url, 500)
        except _Unreachable:
            return (url, 500)

    def find_url(self, urls):
        for url in urls:
            (response_url, status_code) = self.head(url.base)
            if status_code != 200:
                continue

            if response_url.endswith("/"):
                response_url = response_url[:-1]

            return UrlParts(base=response_url, search=url.search, default_search=url.default_search)

        return None

    def get(self, url, headers={}, allow_redirects=True):
        parsed_url = urlparse(url)

        response = self.head(_get_domain(url))
        if response is None:
            return None

        (url, status_code) = response
        if status_code != 200:
            return None

        resolved_url = urlparse(url)
        url = urlunparse(
            (
                resolved_url.scheme,
                resolved_url.netloc,
                parsed_url.path,
                parsed_url.params,
                parsed_url.query,
                parsed_url.fragment,
            )
        )

        tools.log('GET: %s' % redact(url), 'debug')
        request = lambda x: _get(self._cfscrape, url, headers, self._timeout, allow_redirects, x)
        request.url = url

        response = self._request_core(request)
        if _browser_fetch is not None and (self.exc_msg == 'failed Cloudflare protection' or _is_browser_check(response.status_code, getattr(response, 'text', ''))):
            # the built-in client cannot pass the page's browser check: let the host's browser open it
            browser_response = _fetch_in_browser(url, headers)
            if browser_response is not None:
                self.exc_msg = ''
                return browser_response
        return response

    def post(self, url, data, headers={}):
        tools.log('POST: %s' % redact(url), 'debug')
        request = lambda _: self._cfscrape.post(url, data, headers=headers, timeout=self._timeout)
        request.url = url
        return self._request_core(request)
