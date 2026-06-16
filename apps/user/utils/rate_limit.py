import time


class SimpleRateLimit:

    """
    Simple rate limit class.

    Args:
        limit: The maximum number of requests allowed.
        window: The time window in seconds.

    Returns:
        True if the request is limited, False otherwise.

    Example:
        >>> SimpleRateLimit(limit=5, window=60).is_limited(request, key)
        True

        >>> SimpleRateLimit(limit=5, window=60).is_limited(request, key)
        False
    """

    def __init__(self, limit=5, window=60):
        self.limit = limit
        self.window = window

    def is_limited(self, request, key):
        data = request.session.get(key)

        now = time.time()

        if not data:
            request.session[key] = {
                "count": 1,
                "time": now
            }
            return False

        if now - data["time"] > self.window:
            request.session[key] = {
                "count": 1,
                "time": now
            }
            return False

        data["count"] += 1
        request.session[key] = data

        return data["count"] > self.limit
