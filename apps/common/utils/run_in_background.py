import threading
from functools import wraps
import logging

logger = logging.getLogger(__name__)


def run_in_background(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        def run():
            try:
                func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Background task error: {e}")

        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()

    return wrapper
