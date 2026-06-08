import threading
import logging

from functools import wraps


logger = logging.getLogger(__name__)


def run_in_background(_func=None, *, name_prefix=None):
    """
    Universal background decorator.
    Usage:
        @run_in_background
        def func(): ...

        @run_in_background(name_prefix="email")
        def func(): ...
    """

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            thread_name = name_prefix or func.__name__

            def run():
                try:
                    func(*args, **kwargs)
                except Exception as e:
                    logger.error(
                        f"[{thread_name}] Background task error: {e}",
                        exc_info=True
                    )

            thread = threading.Thread(
                target=run,
                name=thread_name,
                daemon=True
            )
            thread.start()

        return wrapper

    # decorator with or without args support
    if _func is None:
        return decorator
    return decorator(_func)
