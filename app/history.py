from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd

from app.calculation import Calculation


class History:
    """
    Manages calculation history using a pandas DataFrame.
    Supports add, clear, save to CSV, and load from CSV.
    """

    COLUMNS = ["a", "b", "operation_name", "result", "timestamp"]

    def __init__(self) -> None:
        self._df = pd.DataFrame(columns=self.COLUMNS)

    def __len__(self) -> int:
        return int(len(self._df))

    def is_empty(self) -> bool:
        return len(self) == 0

    def dataframe(self) -> pd.DataFrame:
        """Return a copy so callers can't mutate internal state accidentally."""
        return self._df.copy()

    def add(self, calc: Calculation) -> None:
        row = asdict(calc)
        # Store timestamp as ISO for easy CSV round-tripping
        row["timestamp"] = calc.timestamp.isoformat()
        self._df = pd.concat([self._df, pd.DataFrame([row], columns=self.COLUMNS)], ignore_index=True)

    def clear(self) -> None:
        self._df = pd.DataFrame(columns=self.COLUMNS)

    def last(self) -> Optional[Calculation]:
        if self.is_empty():
            return None
        row = self._df.iloc[-1].to_dict()
        return Calculation(
            a=float(row["a"]),
            b=float(row["b"]),
            operation_name=str(row["operation_name"]),
            result=float(row["result"]),
            timestamp=datetime.fromisoformat(str(row["timestamp"])),
        )

    def save_csv(self, path: str | Path) -> Path:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self._df.to_csv(path, index=False)
        return path

    def load_csv(self, path: str | Path) -> int:
        """
        Load history from a CSV file. If the file doesn't exist, do nothing.
        Returns the number of rows loaded.
        """
        path = Path(path)
        if not path.exists():
            return 0

        df = pd.read_csv(path)

        # Ensure expected columns exist (in correct order)
        for col in self.COLUMNS:
            if col not in df.columns:
                df[col] = ""  # fallback (shouldn't happen in normal use)

        df = df[self.COLUMNS]
        self._df = df
        return int(len(self._df))