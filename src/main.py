from pathlib import Path
import csv
import json
import sys

# Permet les imports "src." avec : python src/main.py
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import src.analytics as analytics
from src.providers.bloomberg_provider import fetch_bloomberg_prices

DATA_DIR = Path("data/sample")

# "bloomberg" (TD10 final provider), "yahoo" (TD08) or "csv" (local file)
PROVIDER = "bloomberg"

# Must match docs/BLOOMBERG_FIELD_MAPPING.md: APPROVED_SAMPLE (LIVE not demonstrated)
BLOOMBERG_MODE = "APPROVED_SAMPLE"

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def fetch_prices(canonical_ticker):
    """Return canonical rows for one ticker from the selected provider."""
    if PROVIDER == "bloomberg":
        return fetch_bloomberg_prices(canonical_ticker, mode=BLOOMBERG_MODE)
    if PROVIDER == "yahoo":
        # Imported here so the Bloomberg and CSV paths do not need yfinance
        from src.providers.yahoo_provider import CANONICAL_TO_YAHOO, fetch_yahoo_prices

        return fetch_yahoo_prices(CANONICAL_TO_YAHOO[canonical_ticker], canonical_ticker)
    return filter_prices(load_prices(), canonical_ticker)


def provider_label():
    """Honest provider label: an APPROVED_SAMPLE run is never shown as LIVE."""
    if PROVIDER == "bloomberg":
        if BLOOMBERG_MODE == "LIVE":
            return "Bloomberg - LIVE"
        return "Bloomberg stage - APPROVED_SAMPLE"
    if PROVIDER == "yahoo":
        return "Yahoo Finance via yfinance"
    return "Local CSV"


def build_market_snapshot():
    """Shared application result, consumed by the terminal and (TD11) the dashboard."""
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = fetch_prices(instrument["ticker"])
    benchmark_prices = fetch_prices(benchmark["ticker"])

    aligned_instrument, aligned_benchmark = analytics.align_series(
        instrument_prices, benchmark_prices
    )
    instrument_return = analytics.calculate_period_return(aligned_instrument)
    benchmark_return = analytics.calculate_period_return(aligned_benchmark)

    return {
        "provider": provider_label(),
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {"ticker": instrument["ticker"], "name": instrument["name"]},
        "benchmark": {"ticker": benchmark["ticker"], "name": benchmark["name"]},
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": analytics.calculate_relative_performance(
            instrument_return, benchmark_return
        ),
        "instrument_base_100": analytics.calculate_base_100(aligned_instrument),
        "benchmark_base_100": analytics.calculate_base_100(aligned_benchmark),
    }


def main():
    snapshot = build_market_snapshot()
    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print()
    print("Provider")
    print(snapshot["provider"])
    print()
    print("Market configuration")
    print(f"Instrument : {instrument['ticker']} - {instrument['name']}")
    print(f"Benchmark  : {benchmark['name']}")
    print(f"Period     : {snapshot['lookback']}")
    print(f"Interval   : {snapshot['interval']}")
    print(f"Common dates : {len(snapshot['instrument_base_100'])}")
    print()
    print(f"Instrument return : {snapshot['instrument_return']:+.2f}%")
    print(f"Benchmark return  : {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Relative performance")
    print(
        f"{instrument['ticker']} vs {benchmark['ticker']} : "
        f"{snapshot['relative_performance']:+.2f} percentage points"
    )


if __name__ == "__main__":
    main()