import pytest

import operations


def test_add_reuses_calc():
    assert operations.add(2, 4) == 6
    assert operations.compute(2, 4, "add") == 6


def test_subtract():
    assert operations.subtract(10, 3) == 7
    assert operations.compute(10, 3, "subtract") == 7


def test_multiply():
    assert operations.multiply(4, 5) == 20
    assert operations.compute(4, 5, "multiply") == 20


def test_divide():
    assert operations.divide(9, 3) == 3
    assert operations.compute(9, 3, "divide") == 3


def test_divide_by_zero_raises():
    with pytest.raises(operations.DivisionByZeroError):
        operations.divide(1, 0)


def test_unknown_operation_raises():
    with pytest.raises(ValueError):
        operations.compute(1, 2, "modulo")
