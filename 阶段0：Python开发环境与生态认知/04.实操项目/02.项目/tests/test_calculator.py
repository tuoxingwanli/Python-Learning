import pytest

from app.calculator import add, divide

def test_add_two_integers() -> None:
    assert add(2, 3) == 5


def test_divide() -> None:
    assert divide(9, 3) == 3


def test_divide_by_zero() -> None:
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)