from pathlib import Path

from app.calculation import Calculation
from app.history import History
from app.operations import Add


def test_history_starts_empty():
    h = History()
    assert len(h) == 0
    assert h.is_empty() is True
    assert h.last() is None


def test_history_add_and_last():
    h = History()
    calc = Calculation.create(2, 3, "add", Add())
    h.add(calc)

    assert len(h) == 1
    last = h.last()
    assert last is not None
    assert last.a == 2.0
    assert last.b == 3.0
    assert last.operation_name == "add"
    assert last.result == 5.0


def test_history_clear():
    h = History()
    h.add(Calculation.create(1, 1, "add", Add()))
    assert len(h) == 1

    h.clear()
    assert len(h) == 0
    assert h.last() is None


def test_history_save_and_load_round_trip(tmp_path):
    h1 = History()
    h1.add(Calculation.create(2, 3, "add", Add()))
    h1.add(Calculation.create(10, 5, "add", Add()))

    csv_path: Path = tmp_path / "history.csv"
    saved = h1.save_csv(csv_path)
    assert saved.exists()

    h2 = History()
    loaded_count = h2.load_csv(csv_path)
    assert loaded_count == 2
    assert len(h2) == 2

    last = h2.last()
    assert last is not None
    assert last.result == 15.0


def test_history_load_missing_file_does_nothing(tmp_path):
    h = History()
    missing = tmp_path / "nope.csv"
    loaded = h.load_csv(missing)
    assert loaded == 0
    assert len(h) == 0
def test_history_dataframe_returns_copy():
    h = History()

    # empty history -> should return an empty DataFrame
    df_empty = h.dataframe()
    assert df_empty.empty is True

    # add a calculation so dataframe() executes the "non-empty" path
    h.add(Calculation.create(2, 3, "add", Add()))
    df1 = h.dataframe()

    # mutate the returned dataframe
    df1.loc[0, "result"] = 999

    # fetch again; should NOT reflect mutation if copy is returned
    df2 = h.dataframe()
    assert df2.loc[0, "result"] != 999
def test_history_load_csv_missing_column_adds_fallback(tmp_path):
    from pathlib import Path
    import pandas as pd

    # Create CSV missing one required column
    bad_csv = tmp_path / "bad_history.csv"

    # Drop one column from expected columns
    cols = History.COLUMNS[:-1]  # remove last expected column
    df = pd.DataFrame([{col: "test" for col in cols}])
    df.to_csv(bad_csv, index=False)

    h = History()
    loaded = h.load_csv(bad_csv)

    # Should still load 1 row
    assert loaded == 1
    assert len(h) == 1
 
