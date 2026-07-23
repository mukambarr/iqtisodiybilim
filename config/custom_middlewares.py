class HostBasedRoutingMiddleware:
    """
    Route requests to different URLConfs based on hostname.
    """

    HOST_URLCONF_MAP = {
        "admin.iqtisodiybilim.uz": "config.admin_urls",
    }

    DEFAULT_URLCONF = "config.urls"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":", 1)[0]

        request.urlconf = self.HOST_URLCONF_MAP.get(
            host,
            self.DEFAULT_URLCONF,
        )

        return self.get_response(request)
