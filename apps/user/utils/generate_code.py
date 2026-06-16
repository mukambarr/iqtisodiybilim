import random


def generate_6_digit_code():
    """
    Generate a 6 digit code.

    Args:
        None.

    Returns:
        A 6 digit code.

    Example:
        >>> generate_6_digit_code()
        '123456'
    """

    return str(random.randint(100000, 999999))
