FREE_HOURS = 2
RATE = 1
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4


def parking_fee(hours):
    """Calculate parking fee for the given hours. 403644181
    Args: hours (int): Number of parked hours.
    Returns: int: Parking fee in euros.
    """
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee


def is_valid_code(code):
    """Check whether a parking code has a valid length and no spaces.
    Args: code (str): Parking code to validate.
    Returns: bool: True if valid, otherwise False.
    """
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if " " in code:
        return False
    return True


def member_discount(visits):
    """Return the loyalty discount based on the number of visits.
    Args: visits (int): Number of customer visits.
    Returns: int: Discount percentage.
    """
    if visits >= 6:
        return 10
    return 0
