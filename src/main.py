from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analytics import (
    align_series,
    calculate_period_return,
    calculate_base_100,
    calculate_relative_performance
)

from src.providers.yahoo_provider import fetch_prices_for_ticker
from src.providers.bloomberg_provider import fetch_bloomberg_prices


DATA_DIR = ROOT / "data/sample"

LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
PROVIDER_LABEL = "Bloomberg stage - APPROVED_SAMPLE"


def get_first_date(prices):
    return prices[0]["date"]


def get_last_date(prices):
    return prices[-1]["date"]


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def build_market_snapshot(provider="Bloomberg"):
    instruments = load_instruments()

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    if provider == "Bloomberg":
        fetch = fetch_bloomberg_prices
        provider_label = PROVIDER_LABEL
    elif provider == "Yahoo":
        fetch = fetch_prices_for_ticker
        provider_label = "Yahoo Finance"
    else:
        raise ValueError("Unknown provider")

    instrument_prices = fetch(instrument["ticker"])
    benchmark_prices = fetch(benchmark["ticker"])

    aligned_instrument, aligned_benchmark = align_series(instrument_prices, benchmark_prices)

    if len(aligned_instrument) < 2:
        raise ValueError("Not enough common dates")

    ri = calculate_period_return(aligned_instrument)
    rb = calculate_period_return(aligned_benchmark)

    return {
        "instrument": instrument,
        "benchmark": benchmark,
        "provider": provider_label,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument_prices": instrument_prices,
        "benchmark_prices": benchmark_prices,
        "common_dates": [row["date"] for row in aligned_instrument],
        "instrument_return": ri,
        "benchmark_return": rb,
        "relative_performance": calculate_relative_performance(ri, rb),
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark)
    }


def print_market_snapshot(s):

    print("=== MarketPulse ===")

    for key in ["instrument", "benchmark"]:
        asset = s[key]
        prices = s[key + "_prices"]

        print(f"\n{key.capitalize()}")
        print(f"{asset['ticker']} - {asset['name']}")
        print(f"Market: {asset['market']}")
        print(f"Currency: {asset['currency']}")
        print(f"Last price/level: {prices[-1]['close']}")
        print(f"Observations: {len(prices)}")
        print(f"First date: {get_first_date(prices)}")
        print(f"Last date: {get_last_date(prices)}")

    print(f"\nPeriod: {s['lookback']}")
    print(f"Interval: {s['interval']}")
    print(f"Provider: {s['provider']}")

    dates = s["common_dates"]

    print("\n=== Performance Comparison ===")
    print(f"Common observations: {len(dates)}")
    print(f"Common period: {dates[0]} to {dates[-1]}")
    print(f"Instrument return: {s['instrument_return']:.2f}%")
    print(f"Benchmark return: {s['benchmark_return']:.2f}%")
    print(f"Relative performance: {s['relative_performance']:.2f} pp")
    print(f"Instrument base 100: {s['instrument_base_100'][-1]['value']:.2f}")
    print(f"Benchmark base 100: {s['benchmark_base_100'][-1]['value']:.2f}")


def main(provider="Bloomberg"):
    snapshot = build_market_snapshot(provider)
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "Bloomberg")
