FREE_HOURS = 2
RATE = 1
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_fee(hours):
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee

def is_valid_code(code):
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if " " in code:
        return False
    return True


def member_discount(visits):
    """Return the loyalty discount based on the number of visits."""
    if visits >= 6:
        return 10
    return 0
