from calculator import add, multiply, subtract


def test_add() -> None:
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract() -> None:
    assert subtract(5, 2) == 3
    assert subtract(2, 5) == -3


def test_multiply() -> None:
    assert multiply(4, 3) == 12
    assert multiply(-2, 3) == -6
