"""Unit tests for src/analytics.py (moved out of the module in TD12).

Run from the repository root:  python -m pytest tests/
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analytics import (  # noqa: E402
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    index_by_date,
)


def obs(ticker, *rows):
    return [{"date": d, "ticker": ticker, "close": c} for d, c in rows]


ASSET = obs("AAPL", ("2026-01-01", 100.0), ("2026-01-02", 110.0), ("2026-01-03", 120.0))
BENCH = obs("SPY", ("2026-01-02", 210.0), ("2026-01-01", 200.0), ("2026-01-04", 220.0))


def test_index_by_date():
    assert index_by_date(ASSET) == {r["date"]: r for r in ASSET}
    assert index_by_date([]) == {}


def test_index_by_date_doublon_garde_le_dernier():
    rows = obs("X", ("2026-01-01", 1.0), ("2026-01-01", 2.0))
    assert index_by_date(rows) == {"2026-01-01": rows[1]}


def test_align_series():
    a, b = align_series(ASSET, BENCH)
    assert a == [ASSET[0], ASSET[1]]
    assert b == [BENCH[1], BENCH[0]]


def test_align_series_sans_date_commune():
    assert align_series([], []) == ([], [])
    assert align_series(ASSET[2:], BENCH[2:]) == ([], [])


@pytest.mark.parametrize("closes, attendu", [
    ([100.0, 120.0], 20.0),
    ([100.0, 80.0], -20.0),
    ([100.0, 150.0, 100.0], 0.0),
    ([100.0], 0.0),
    (["100", "110"], 10.0),
    ([100.0, 0.0], -100.0),
])
def test_period_return(closes, attendu):
    prices = [{"close": c} for c in closes]
    assert calculate_period_return(prices) == pytest.approx(attendu)


def test_base_100():
    avant = [r.copy() for r in ASSET]
    result = calculate_base_100(ASSET)
    assert [r["date"] for r in result] == [r["date"] for r in ASSET]
    assert [r["ticker"] for r in result] == ["AAPL"] * 3
    assert [r["value"] for r in result] == pytest.approx([100.0, 110.0, 120.0])
    assert ASSET == avant


@pytest.mark.parametrize("func", [calculate_period_return, calculate_base_100])
def test_serie_vide(func):
    with pytest.raises(ValueError, match="empty series"):
        func([])


@pytest.mark.parametrize("func", [calculate_period_return, calculate_base_100])
def test_prix_initial_zero(func):
    with pytest.raises(ZeroDivisionError, match="Initial price"):
        func(obs("X", ("2026-01-01", 0.0), ("2026-01-02", 10.0)))


@pytest.mark.parametrize("actif, indice, attendu", [
    (10.0, 5.0, 5.0),
    (5.0, 10.0, -5.0),
    (7.0, 7.0, 0.0),
    (-2.0, -8.0, 6.0),
])
def test_relative_performance(actif, indice, attendu):
    assert calculate_relative_performance(actif, indice) == pytest.approx(attendu)




if __name__ == "__main__":
    raise SystemExit(pytest.main(["-v", __file__]))
