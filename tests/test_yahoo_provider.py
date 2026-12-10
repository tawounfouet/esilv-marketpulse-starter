"""Network test for src/providers/yahoo_provider.py (moved out of the module in TD12).

Requires Internet access to Yahoo Finance. Run from the repository root:
python -m pytest tests/test_yahoo_provider.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from providers.yahoo_provider import YAHOO_SYMBOL_MAPPING, fetch_yahoo_prices  # noqa: E402


def test_fetch_yahoo_prices():

    for canonical_ticker, symbol in YAHOO_SYMBOL_MAPPING.items():

        rows = fetch_yahoo_prices(
            symbol,
            canonical_ticker,
            period="1mo",
            interval="1d"
        )

        # Vérification que des données ont été récupérées
        assert len(rows) > 0, "No data returned"

        for row in rows:

            # Vérification du ticker
            assert row["ticker"] == canonical_ticker

            # Vérification des types
            assert isinstance(row["date"], str)
            assert isinstance(row["open"], float)
            assert isinstance(row["high"], float)
            assert isinstance(row["low"], float)
            assert isinstance(row["close"], float)
            assert isinstance(row["volume"], int)

            # Vérification de la cohérence des prix
            assert row["high"] >= row["low"]
            assert row["high"] >= row["open"]
            assert row["high"] >= row["close"]
            assert row["low"] <= row["open"]
            assert row["low"] <= row["close"]
            assert row["volume"] >= 0

        print(f"Test passed for {canonical_ticker}")
        print(f"Number of observations: {len(rows)}")
        print(f"First observation: {rows[0]}")
        print()


if __name__ == "__main__":
    test_fetch_yahoo_prices()
