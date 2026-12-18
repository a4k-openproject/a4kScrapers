* [v2.101.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.101.1):
  * Read magnet links whose & is escaped as &amp; (pages returned as rendered HTML)

* [v2.101.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.101.0):
  * Add request.set_browser_fetch(fn): a host with a real browser can open pages behind a browser check
  * Bring back leet and magnetdl, searched only when a browser fetch is set

* [v2.100.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.100.1):
  * Skip mirrors that do not answer at all (no DNS, refused, timed out) and try the next one
  * Outside Kodi, keep cached mirror order and request headers for the run
  * Fix saving request headers to the cache
  * Change yts domain
  * Remove leet, magnetdl and torrentz2 (no working site)

* [v2.100.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.100.0):
  * Add get_quick(): providers that return debrid-cached results fast, for a quick first search
  * Torrentio: read the hash of debrid-cached results, retry a thin cached answer once
  * Redact debrid keys from logged urls and errors

* [v2.99.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.99.0):
  * Fix mediafusion returning no results (new response format, retired instance removed)
  * Change bitsearch domain

* [v2.98.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.98.0):
  * Add knaben provider
  * Fix show pack filter failing on missing no_seasons (falls back to the requested season)

* [v2.97.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.97.0):
  * Add piratebay title search fallback

* [v2.96.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.96.0):
  * Add better mediafusion public instance as primary with other kept as fallback

* [v2.95.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.95.0):
  * Change mediafusion public instance (elfhosted depricated)

* [v2.94.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.94.0):
  * Fix bitsearch

* [v2.93.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.93.0):
  * Update mediafusion

* [v2.92.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.92.0):
  * ignore b32toHex conversion issues

* [v2.91.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.91.0):
  * remove bitlord (down)

* [v2.90.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.90.0):
  * add mediafusion
  * remove torrentioelf (eol & too many issues)

* [v2.89.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.89.0):
  * bring back magnetdl

* [v2.88.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.88.0):
  * increase bitsearch limit

* [v2.87.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.87.0):
  * remove magnetdl, torrentgalaxy
  * bring back nyaa

* [v2.86.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.86.0):
  * remove anirena and glo

* [v2.85.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.85.0):
  * fix torrentio-elfhosted
  * add piratebay uhd categories

* [v2.84.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.84.0):
  * remove torrentdownload
  * add torrentio-elfhosted

* [v2.83.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.83.0):
  * remove btdig, torrentapi

* [v2.82.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.82.0):
  * add rutor

* [v2.81.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.81.0):
  * update urls for eztv, glo, leet, torrentgalaxy, torrentz2
  * remove lime, nyaa
  * add anirena
  * retry on 500

* [v2.80.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.80.0):
  * update torrentz2 url

* [v2.79.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.79.0):
  * size fix for bitsearch

* [v2.78.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.78.0):
  * movie queries with imdb id ignore title year properly
  * ep_size for torrentio
  * remove bitcq - dead

* [v2.77.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.77.0):
  * movie queries with imdb id ignore title year
  * bitsearch results sort by size without category
  * torrentapi token retrieval error handling
  * btscene removal - down

* [v2.76.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.76.0):
  * zooqle removal - blocked

* [v2.75.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.75.0):
  * url updates
  * bt4g removal - cfv2
  * bitsearch fix

* [v2.74.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.74.0):
  * improve torrentio episode filtering

* [v2.73.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.73.0):
  * support streaming urls

* [v2.72.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.72.0):
  * strip redundant info from torrentio release titles
  * verify torrentio ssl cert
  * fix movie alternative name transformation
  * update sorting for torrentdownload

* [v2.71.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.71.0):
  * remove solidtorrents - dead
  * remove torrentparadise - broken search
  * remove eztv - keeping only eztv_api
  * add torrentio

* [v2.70.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.70.0):
  * bring back bitcq
  * propagate pre-emptive termination exc from request

* [v2.69.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.69.0):
  * change torrentz2 url
  * fix piratebay matching by tv episode title

* [v2.68.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.68.1):
  * small refactoring

* [v2.68.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.68.0):
  * add bitsearch

* [v2.67.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.67.0):
  * ignore result title when filtering on eztv_api

* [v2.66.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.66.0):
  * additional scrape of eztv based on their api supporting imdb ids

* [v2.65.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.65.0):
  * remove bitcq - dead
  * remove scenerls - dropping hosters support

* [v2.64.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.64.0):
  * remove btdb - dead links

* [v2.63.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.63.0):
  * remove 7torrents - its slow and does not get updated
  * remove skytorrents - dead links
  * remove extratorrents - dead links
  * skip head requests for lime

* [v2.62.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.62.0):
  * test fixes and handle head request exceptions

* [v2.61.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.61.0):
  * add 7torrents
  * exclude more keywords for movie titles
  * remove dead url for extratorrent
  * sort solidtorrents by size

* [v2.60.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.60.0):
  * allow only movie results where the expected title is followed by the expected year
  * add additional check if the movie result is actually an episode
  * fix rare issue of title being an empty string after cleanup breaking the tags check
  * change the request logs to debug level

* [v2.59.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.59.0):
  * remove torrenttm

* [v2.58.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.58.0):
  * fix btdb seeds info
  * switch default skytorrents url

* [v2.57.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.57.0):
  * improve country code cleanup from release title

* [v2.56.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.56.0):
  * bring back official btdb url

* [v2.55.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.55.0):
  * fix torrent-paradise searching for packs

* [v2.54.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.54.0):
  * add bitcq and torrent-paradise

* [v2.53.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.53.0):
  * remove ext.to (behind cf v2)
  * add torrenttm
  * support base32 hashes

* [v2.52.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.52.0):
  * trim invalid symbol from hashes
  * ignore invalid hashes

* [v2.51.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.51.0):
  * added btdig and extratorrent

* [v2.50.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.50.0):
  * use proper category and sorting for bt4g

* [v2.49.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.49.0):
  * do not retry slow responses

* [v2.48.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.48.0):
  * check if headers are cached

* [v2.47.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.47.0):
  * support a4kStreaming db

* [v2.46.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.46.0):
  * use external caching

* [v2.45.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.45.0):
  * update urls
  * remove movcr

* [v2.44.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.44.0):
  * skip torrentapi 'no result' retries outside CI

* [v2.43.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.43.0):
  * remove the cache locking

* [v2.42.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.42.0):
  * more caching error handling

* [v2.41.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.41.0):
  * add caching fallbacks

* [v2.40.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.40.0):
  * fix file open issues on KODI 19

* [v2.39.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.39.0):
  * use local cache for tokens and head requests

* [v2.38.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.38.0):
  * revert btdb

* [v2.37.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.37.0):
  * added bt4g, btscene, ext, glodls

* [v2.36.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.36.0):
  * fix KODI 19 Matrix support

* [v2.35.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.35.0):
  * enable btdb and skytorrents with new urls

* [v2.34.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.34.0):
  * disable btdb and skytorrents - cf challenge

* [v2.33.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.33.0):
  * drop rlsbb as it uses new cf protection now
  * filter out torrents from dilnix
  * bring back torrentz2 with new url
  * remove torrentapi filter of full bd rips

* [v2.32.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.32.0):
  * drop eztv bad url

* [v2.31.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.31.0):
  * disable torrentz2 (site is down)

* [v2.30.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.30.0):
  * more show pack checks

* [v2.29.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.29.0):
  * re-enable torrentz2 with updated urls
  * update skytorrents urls and query params

* [v2.28.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.28.1):
  * update tags removal when separated by -

* [v2.28.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.28.0):
  * ignore episode title match when episode title matches the show title

* [v2.27.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.27.0):
  * update movcr
  * strip apostrophes from title

* [v2.26.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.26.1):
  * fix cache py2 compatibility

* [v2.26.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.26.0):
  * update cloudscraper to 1.2.42

* [v2.25.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.25.0):
  * re-enable yts
  * change btdb.io to btdb.eu again
  * update cloudscraper to 1.2.40

* [v2.24.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.24.2):
  * include cf cookies from cloudscraper

* [v2.24.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.24.1):
  * multi-threading fixes

* [v2.24.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.24.0):
  * exclude tvshow queries from adult content filter
  * preserve cf cookies in order not to solve the challenge on each request
  * disable yts as their api is down

* [v2.23.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.23.1):
  * fix piratebay size
  * fix some more file sizes

* [v2.23.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.23.0):
  * re-enable piratebay

* [v2.22.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.22.0):
  * update cloudscraper (1.2.36 -> 1.2.37-dev)
  * retry if cf returns new challenge
  * disable torrentz2 as it is down
  * temporary disable piratebay (needs update)
  * handle bitlord timeout issue

* [v2.21.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.21.0):
  * fix country meta may be a list
  * filter more adult movie results
  * filter rare case of season pack showing as movie result
  * update cloudscraper (1.2.34 -> 1.2.36)

* [v2.20.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.20.0):
  * exclude development files from release

* [v2.19.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.19.0):
  * update cloudscraper (1.2.32 -> 1.2.34)
  * handle endless redirects (https to http to https to http...)
  * display pretty error message for max retries exceeded

* [v2.18.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.18.0):
  * support for imdb id from Seren 2.0 meta

* [v2.17.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.17.0):
  * update torrentz2 filter to reuse the same general title match
  * remove eniahd from the release groups blacklist
  * fix encoding issue in release title cleanup

* [v2.16.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.16.0):
  * deprioritize urls if cf fails or timeout occurs
  * do not query season and show packs for episodes from a still airing season

* [v2.15.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.15.1):
  * fix show packs could not contain the target season
  * more incomplete seasons blacklist

* [v2.15.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.15.0):
  * add torrentdownload - doesn't require extra query and returns same results as torrentdownloads
  * remove torrentdownloads
  * filter out release groups known for incomplete seasons

* [v2.14.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.14.0):
  * support year ranges
  * other show pack title matching improvements
  * fix some size rounding

* [v2.13.3](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.13.3):
  * remove repeated whitespace after title cleanup

* [v2.13.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.13.2):
  * make the regex match expect the season/episode identifier follow right after the show name

* [v2.13.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.13.1):
  * fix show pack season range match

* [v2.13.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.13.0):
  * do not try next site url when cf challenge fails
  * sort magnetdl and lime results by seeders
  * remove directdl as they have disabled their API
  * remove torrentz2 and rename torrentz2_ to torrentz2
  * re-enable movcr with new url
  * fix season 1 search matching season 10

* [v2.12.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.12.0):
  * update cloudscraper (1.2.30 -> 1.2.32)
  * support parsing size with thousands separator

* [v2.11.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.11.0):
  * improved type matching (season vs show pack)
  * time spent for each scraper available in log
  * other small changes

* [v2.10.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.10.1):
  * torrentapi speedup

* [v2.10.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.10.0):
  * update cloudscraper (1.2.24 -> 1.2.30)

* [v2.9.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.9.0):
  * filter performance improvements
  * few new cases added to the show pack filter

* [v2.8.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.8.2):
  * update urls
  * disable movcr and torrentz2 (they've been down for some time now)
  * increase kickass timeout from 10 to 15 sec
  * slightly increase torrentapi wait between requests from 2 sec to 2.3 sec in effort to fix an issue of torrentapi occasionally not returning results
  * fix rare case of infinite head requests crashing with max recursion exception

* [v2.8.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.8.1):
  * rename cancel func to cancel_operations to be used by the next version of Seren
  * don't log a full stacktrace on PreemptiveCancellation exception

* [v2.8.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.8.0):
  * fix btdb
  * update cloudscraper (1.2.20 -> 1.2.24)

* [v2.7.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.7.0):
  * update cloudscraper (1.2.16 -> 1.2.20)

* [v2.6.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.6.2):
  * fix python3 compatibility

* [v2.6.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.6.1):
  * update cloudscraper (1.2.15 -> 1.2.16)
  * switch to btdb.io (they moved away from btdb.eu)

* [v2.6.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.6.0):
  * switch to VeNoMouS's cfscrape

* [v2.5.5](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.5.5):
  * fix directdl

* [v2.5.4](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.5.4):
  * fix cfscrape
  * cleanup dead urls from list

* [v2.5.3](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.5.3):
  * update btdb query params

* [v2.5.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.5.2):
  * filter full bd rips from torrentapi

* [v2.5.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.5.1):
  * ignore single episodes in pack filter

* [v2.5.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.5.0):
  * clean non ascii from query

* [v2.4.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.4.1):
  * update tvshows query filters

* [v2.4.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.4.0):
  * user proper categories

* [v2.3.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.3.1):
  * fix forcing of token refresh

* [v2.3.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.3.0):
  * use bitlord rest api instead of html parsing

* [v2.2.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.2.0):
  * improve show packs filter

* [v2.1.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.1.1):
  * add ability to trigger optimization of provider urls

* [v2.1.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.1.0):
  * refactor show packs filter

* [v2.0.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-2.0.0):
  * support for optimization of provider urls

* [v1.9.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.9.0):
  * add provider cancelation support

* [v1.8.5](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.8.5):
  * fix issue causing Seren's RD resolver magnet parsing to fail

* [v1.8.4](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.8.4):
  * ensure always returning magnet url in results

* [v1.8.3](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.8.3):
  * skip head requests for showrss and torrentapi

* [v1.8.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.8.2):
  * update cfscrape

* [v1.8.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.8.1):
  * cached provider should return empty results for tvshow queries

* [v1.8.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.8.0):
  * move cache requests to a separate "cached" provider

* [v1.7.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.7.0):
  * use head requests to handle redirects and cache the resulting urls for 12 hours

* [v1.6.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.6.0):
  * update cfscrape

* [v1.5.3](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.5.3):
  * add result names in debug log

* [v1.5.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.5.2):
  * refactor title matching

* [v1.5.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.5.1):
  * clean apostrophes from titles
  * additional matching in show pack filter

* [v1.5.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.5.0):
  * bring back magnetdl

* [v1.4.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.4.1):
  * fix nyaa seeds parsing

* [v1.4.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.4.0):
  * remove magnetdl (site is down)

* [v1.3.3](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.3.3):
  * update zooqle urls

* [v1.3.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.3.2):
  * update cfscrape

* [v1.3.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.3.1):
  * specials filtering by title

* [v1.3.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.3.0):
  * added btdb

* [v1.2.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.2.0):
  * use less and more specific queries for torrentapi

* [v1.1.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.1.2):
  * handle cf challenge solve failure

* [v1.1.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.1.1):
  * log cf page response only on ci

* [v1.1.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.1.0):
  * add skytorrents and solidtorrents

* [v1.0.2](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.0.2):
  * skip hoster requests if no supported hosts are provided 

* [v1.0.1](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.0.1):
  * skip head requests for scenerls

* [v1.0.0](https://github.com/a4k-openproject/a4kScrapers/releases/tag/a4kScrapers-1.0.0):
  * additional rlsbb fallback
  * update cfscrape

* [v0.2.19->v0.0.2](https://github.com/a4k-openproject/a4kScrapers/compare/btScraper-0.0.1...a4kScrapers-0.2.19)

* [v0.0.1](https://github.com/a4k-openproject/a4kScrapers/commit/f6bddc3e503a173b6a83d9f487918a3cf7e5ad11)
