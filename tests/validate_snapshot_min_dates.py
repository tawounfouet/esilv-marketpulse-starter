"""TD11 - build_market_snapshot() refuse moins de 2 dates communes.

À lancer depuis la racine du dépôt : python tests/validate_snapshot_min_dates.py
Données fictives en mémoire : aucune acquisition Bloomberg ni Yahoo.
"""

import sys
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import src.main as main  # noqa: E402


def fake_row(ticker, date, close):
    return {
        "date": date, "ticker": ticker,
        "open": close, "high": close, "low": close, "close": close, "volume": 1000,
    }


def snapshot_from(aapl_rows, sp500_rows):
    """Construit un snapshot en remplaçant le provider par des séries fictives."""
    fake_series = {"AAPL": aapl_rows, "SP500": sp500_rows}
    original = main.fetch_bloomberg_prices
    main.fetch_bloomberg_prices = lambda ticker, mode="APPROVED_SAMPLE": fake_series[ticker]
    try:
        return main.build_market_snapshot()
    finally:
        main.fetch_bloomberg_prices = original


def expect_value_error(aapl_rows, sp500_rows, label):
    try:
        snapshot_from(aapl_rows, sp500_rows)
    except ValueError as exc:
        print(f"{label} : ValueError OK ({exc})")
    else:
        raise AssertionError(f"{label} : ValueError attendue")


# 0 date commune : aucune comparaison possible
expect_value_error(
    [fake_row("AAPL", "2026-11-18", 100.0)],
    [fake_row("SP500", "2026-11-19", 200.0)],
    "0 date commune",
)

# 1 date commune : un seul point, pas de rendement mesurable
expect_value_error(
    [fake_row("AAPL", "2026-11-18", 100.0), fake_row("AAPL", "2026-11-19", 110.0)],
    [fake_row("SP500", "2026-11-19", 200.0), fake_row("SP500", "2026-11-20", 210.0)],
    "1 date commune",
)

# 2 dates communes : le snapshot est construit avec toutes ses clés
snapshot = snapshot_from(
    [fake_row("AAPL", "2026-11-18", 100.0), fake_row("AAPL", "2026-11-19", 110.0)],
    [fake_row("SP500", "2026-11-18", 200.0), fake_row("SP500", "2026-11-19", 210.0)],
)
expected_keys = {
    "provider", "lookback", "interval", "instrument", "benchmark",
    "instrument_return", "benchmark_return", "relative_performance",
    "instrument_base_100", "benchmark_base_100",
}
assert set(snapshot) == expected_keys
assert len(snapshot["instrument_base_100"]) == 2
assert isclose(snapshot["instrument_return"], 10.0, abs_tol=1e-9)
assert isclose(snapshot["benchmark_return"], 5.0, abs_tol=1e-9)
assert isclose(snapshot["relative_performance"], 5.0, abs_tol=1e-9)
print("2 dates communes : snapshot valide OK (AAPL +10.00 %, SP500 +5.00 %, +5.00 pts)")

# Données approuvées réelles : le cas normal fonctionne toujours
real = main.build_market_snapshot()
assert len(real["instrument_base_100"]) >= 2
print(f"APPROVED_SAMPLE : {len(real['instrument_base_100'])} dates communes OK")

print("Tous les tests TD11 (dates communes minimales) ont réussi.")
