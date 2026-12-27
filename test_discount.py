from parking import member_discount


def test_discount_zero_visits_403644181():
    assert member_discount(0) == 0


def test_discount_five_visits_403644181():
    assert member_discount(5) == 0


def test_discount_six_visits_403644181():
    assert member_discount(6) == 10


def test_discount_eight_visits_403644181():
    assert member_discount(8) == 10
