from datetime import datetime

import pytest

from app.calculation import Calculation
from app.operations import Add, Divide


def test_calculation_create_add():
    calc = Calculation.create(2, 3, "add", Add())
    assert calc.a == 2.0
    assert calc.b == 3.0
    assert calc.operation_name == "add"
    assert calc.result == 5.0
    assert isinstance(calc.timestamp, datetime)


def test_calculation_create_divide():
    calc = Calculation.create(10, 2, "divide", Divide())
    assert calc.result == 5.0


def test_calculation_create_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        Calculation.create(10, 0, "divide", Divide())