def get_client_ip(request):
    """
    Get the client IP address from the request.

    Args:
        request: The request object.

    Returns:
        The client IP address.

    Example:
        >>> get_client_ip(request)
        '127.0.0.1'
    """

    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")

    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()

    return request.META.get("REMOTE_ADDR")
