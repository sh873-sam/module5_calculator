from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from app.operations import Operation


@dataclass(frozen=True)
class Calculation:
    """Represents a single calculation event."""

    a: float
    b: float
    operation_name: str
    result: float
    timestamp: datetime

    @classmethod
    def create(cls, a: float, b: float, operation_name: str, operation: Operation) -> "Calculation":
        """Create a Calculation by executing the provided operation."""
        result = operation.execute(float(a), float(b))
        return cls(
            a=float(a),
            b=float(b),
            operation_name=str(operation_name),
            result=float(result),
            timestamp=datetime.now(timezone.utc),
        )