from pathlib import Path
import json
import sys

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.yahoo_provider import YAHOO_SYMBOL_MAPPING, fetch_yahoo_prices


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
PROVIDER_LABEL = "Yahoo Finance via yfinance"
LOOKBACK = "1mo"
INTERVAL = "1d"
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
MIN_COMMON_SESSIONS = 2


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def fetch_prices(asset):
    """
    Retrieve canonical observations for one asset from Yahoo Finance.
    """
    canonical_ticker = asset["ticker"]
    yahoo_symbol = YAHOO_SYMBOL_MAPPING[canonical_ticker]
    return fetch_yahoo_prices(
        yahoo_symbol,
        canonical_ticker,
        period=LOOKBACK,
        interval=INTERVAL,
    )


def display_asset(title, asset, prices, period_return, show_currency=True):
    """
    Display a standardized summary for an instrument or a benchmark.
    """
    currency_suffix = f" {asset.get('currency', '')}" if show_currency else ""

    print(title)
    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Market       : {asset['market']}")
    print(f"Observations : {len(prices)}")
    print(
        f"First close  : {float(prices[0]['close']):.2f}{currency_suffix}"
        f" ({prices[0]['date']})"
    )
    print(
        f"Last close   : {float(prices[-1]['close']):.2f}{currency_suffix}"
        f" ({prices[-1]['date']})"
    )
    print(f"Period return: {period_return:+.2f}%")


def main():
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    raw_instrument_prices = fetch_prices(instrument)
    raw_benchmark_prices = fetch_prices(benchmark)

    instrument_prices, benchmark_prices = align_series(
        raw_instrument_prices,
        raw_benchmark_prices,
    )

    if len(instrument_prices) < MIN_COMMON_SESSIONS:
        print("=== MarketPulse ===")
        print(f"Data source: {PROVIDER_LABEL}")
        print()
        print(
            f"Insufficient data: {len(instrument_prices)} common session(s) "
            f"between {instrument['ticker']} and {benchmark['ticker']} "
            f"(at least {MIN_COMMON_SESSIONS} required to compute returns)."
        )
        sys.exit(1)

    start_date = instrument_prices[0]["date"]
    end_date = instrument_prices[-1]["date"]

    instrument_return = calculate_period_return(instrument_prices)
    benchmark_return = calculate_period_return(benchmark_prices)
    instrument_base_100 = calculate_base_100(instrument_prices)
    benchmark_base_100 = calculate_base_100(benchmark_prices)
    relative_performance = calculate_relative_performance(
        instrument_return,
        benchmark_return,
    )

    print("=== MarketPulse ===")
    print(f"Data source: {PROVIDER_LABEL}")
    print(f"Period     : {LOOKBACK_LABEL}")
    print(f"Interval   : {INTERVAL_LABEL}")
    print(f"Common period: {start_date} -> {end_date}")
    print()
    display_asset("Instrument", instrument, instrument_prices, instrument_return)
    print()
    display_asset(
        "Benchmark",
        benchmark,
        benchmark_prices,
        benchmark_return,
        show_currency=False,
    )
    print()
    print("Performance comparison")
    print(f"Common dates        : {len(instrument_prices)}")
    print(f"Relative performance: {relative_performance:+.2f} percentage points")
    print()
    print("Base 100 comparison")
    for series in (instrument_base_100, benchmark_base_100):
        first, last = series[0], series[-1]
        print(f"{first['ticker']}: {first['value']:.2f} -> {last['value']:.2f}")


if __name__ == "__main__":
    main()
