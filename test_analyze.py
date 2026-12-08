# test_analyze.py
from analyze import clean_rows


def test_clean_rows_drops_missing_temperature():
    rows = [
        {"timestamp": "2026-03-01 08:00", "temperature": "21.3", "humidity": "45.2"},
        {"timestamp": "2026-03-01 09:00", "temperature": "", "humidity": "46.0"},
    ]
    assert len(clean_rows(rows)) == 1
