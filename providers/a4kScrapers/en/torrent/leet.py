# -*- coding: utf-8 -*-

from providerModules.a4kScrapers import core

class sources(core.DefaultExtraQuerySources):
    browser_check = True  # the site answers searches with a browser check: needs request.set_browser_fetch

    def __init__(self, *args, **kwargs):
        super(sources, self).__init__(__name__, *args, **kwargs)
