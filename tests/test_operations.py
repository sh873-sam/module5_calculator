import pytest

from app.operations import (
    Add,
    Divide,
    Multiply,
    OperationFactory,
    Power,
    Root,
    Subtract,
)


def test_add():
    assert Add().execute(2, 3) == 5


def test_subtract():
    assert Subtract().execute(5, 3) == 2


def test_multiply():
    assert Multiply().execute(2, 4) == 8


def test_divide():
    assert Divide().execute(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        Divide().execute(10, 0)


def test_power():
    assert Power().execute(2, 3) == 8


def test_root():
    assert Root().execute(9, 2) == 3


def test_root_zero():
    with pytest.raises(ZeroDivisionError):
        Root().execute(9, 0)


def test_factory_valid():
    op = OperationFactory.create("add")
    assert op.execute(2, 2) == 4


def test_factory_valid_symbol():
    op = OperationFactory.create("+")
    assert op.execute(2, 2) == 4


def test_factory_invalid():
    with pytest.raises(ValueError):
        OperationFactory.create("nope")