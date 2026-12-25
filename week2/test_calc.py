from calc import minus, double


def test_minus():
    assert minus(10, 3) == 7
    assert minus(3, 10) == -7


def test_double():
    assert double(5) == 10
    assert double(0) == 0