from parking import parking_fee, is_valid_code


# Tests for parking_fee

def test_parking_fee_zero_hours_403644181():
    assert parking_fee(0) == 0


def test_parking_fee_two_hours_403644181():
    assert parking_fee(2) == 0


def test_parking_fee_three_hours_403644181():
    assert parking_fee(3) == 1


def test_parking_fee_four_hours_403644181():
    assert parking_fee(4) == 2


def test_parking_fee_six_hours_403644181():
    assert parking_fee(6) == 4


def test_parking_fee_seven_hours_403644181():
    assert parking_fee(7) == 5


def test_parking_fee_eight_hours_403644181():
    assert parking_fee(8) == 5


# Tests for is_valid_code

def test_code_length_8_403644181():
    assert is_valid_code("ABCDEFG1") is False


def test_code_length_9_403644181():
    assert is_valid_code("ABCDEFG12") is True


def test_code_length_13_403644181():
    assert is_valid_code("ABCDEFGHIJKLM") is True


def test_code_length_14_403644181():
    assert is_valid_code("ABCDEFGHIJKLMN") is False


def test_empty_code_403644181():
    assert is_valid_code("") is False


def test_code_with_space_403644181():
    assert is_valid_code("ABCD EF12") is False
