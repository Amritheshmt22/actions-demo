from app import multiply

def test_positive():
    assert multiply(2, 3) == 6

def test_zero():
    assert multiply(4, 0) == 0

def test_negative():
    assert multiply(-2, -3) == 6