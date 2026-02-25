from __future__ import annotations

from abc import ABC, abstractmethod


class Operation(ABC):
    """Strategy base class for calculator operations."""

    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        """Execute the operation."""
        raise NotImplementedError  # pragma: no cover


class Add(Operation):
    def execute(self, a: float, b: float) -> float:
        return a + b


class Subtract(Operation):
    def execute(self, a: float, b: float) -> float:
        return a - b


class Multiply(Operation):
    def execute(self, a: float, b: float) -> float:
        return a * b


class Divide(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b


class Power(Operation):
    def execute(self, a: float, b: float) -> float:
        return a**b


class Root(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot take zeroth root.")
        return a ** (1 / b)


class OperationFactory:
    """Factory pattern for creating operation instances."""

    _operations = {
        "add": Add,
        "+": Add,
        "subtract": Subtract,
        "-": Subtract,
        "multiply": Multiply,
        "*": Multiply,
        "divide": Divide,
        "/": Divide,
        "power": Power,
        "^": Power,
        "root": Root,
    }

    @classmethod
    def create(cls, operation_name: str) -> Operation:
        key = operation_name.strip().lower()
        if key not in cls._operations:
            raise ValueError(f"Invalid operation: {operation_name}")
        return cls._operations[key]()