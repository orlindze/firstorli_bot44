import logging
from functools import wraps

logger = logging.getLogger(__name__)

def async_log_function_call(func):
    """Декоратор для асинхронних функцій"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        logger = logging.getLogger(func.__module__)
        msg = f"Відбувся виклик функції '{func.__name__}'"
        logger.info(msg=msg)
        return await func(*args, **kwargs)
    return wrapper

def sync_log_function_call(func):
    """Декоратор для звичайних (синхронних) функцій"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger = logging.getLogger(func.__module__)
        logger.info(f"Відбувся виклик функції '{func.__name__}'")
        return func(*args, **kwargs)
    return wrapper