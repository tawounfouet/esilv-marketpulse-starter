from pathlib import Path
import json
import os
import sys

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import fetch_bloomberg_prices, provider_label


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK = "1mo"
INTERVAL = "1d"
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
MIN_COMMON_SESSIONS = 2

# Provider selection: "bloomberg" (default, TD10) or "yahoo" (TD08).
# Example: MARKETPULSE_PROVIDER=yahoo python src/main.py
SUPPORTED_PROVIDERS = ("bloomberg", "yahoo")
PROVIDER = os.environ.get("MARKETPULSE_PROVIDER", "bloomberg").strip().lower()


def get_provider():
    if PROVIDER not in SUPPORTED_PROVIDERS:
        raise ValueError(
            f"Unknown MARKETPULSE_PROVIDER '{PROVIDER}' "
            f"(expected one of: {', '.join(SUPPORTED_PROVIDERS)})."
        )
    return PROVIDER


def get_provider_label():
    if get_provider() == "yahoo":
        return "Yahoo Finance via yfinance"
    return provider_label()


PROVIDER_LABEL = get_provider_label()


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def fetch_prices(asset):
    """
    Retrieve canonical observations for one asset from the selected provider.
    """
    canonical_ticker = asset["ticker"]

    if get_provider() == "yahoo":
        # Imported lazily so the Bloomberg path does not require yfinance.
        from providers.yahoo_provider import YAHOO_SYMBOL_MAPPING, fetch_yahoo_prices

        return fetch_yahoo_prices(
            YAHOO_SYMBOL_MAPPING[canonical_ticker],
            canonical_ticker,
            period=LOOKBACK,
            interval=INTERVAL,
        )

    return fetch_bloomberg_prices(canonical_ticker)


def describe_asset(asset, prices, period_return):
    """Asset metadata plus the facts the terminal and dashboard display."""
    return {
        "ticker": asset["ticker"],
        "name": asset["name"],
        "market": asset.get("market"),
        "currency": asset.get("currency"),
        "observations": len(prices),
        "start_date": prices[0]["date"],
        "end_date": prices[-1]["date"],
        "first_close": float(prices[0]["close"]),
        "last_close": float(prices[-1]["close"]),
        "period_return": period_return,
    }


def build_market_snapshot():
    """
    Build the shared MarketPulse snapshot consumed by the terminal (main.py),
    the notebooks and the dashboard (dashboard.py).

    Top-level keys:
        provider, lookback, interval,
        instrument, benchmark                  (see describe_asset)
        instrument_return, benchmark_return, relative_performance,
        instrument_base_100, benchmark_base_100

    Both series are aligned on their common dates before any calculation,
    so instrument and benchmark share the same start_date / end_date.
    """
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    aligned_instrument, aligned_benchmark = align_series(
        fetch_prices(instrument),
        fetch_prices(benchmark),
    )

    if len(aligned_instrument) < MIN_COMMON_SESSIONS:
        raise ValueError(
            f"Insufficient data: {len(aligned_instrument)} common session(s) "
            f"between {instrument['ticker']} and {benchmark['ticker']} "
            f"(at least {MIN_COMMON_SESSIONS} required to compute returns)."
        )

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)

    return {
        "provider": get_provider_label(),
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": describe_asset(instrument, aligned_instrument, instrument_return),
        "benchmark": describe_asset(benchmark, aligned_benchmark, benchmark_return),
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(
            instrument_return,
            benchmark_return,
        ),
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def print_asset(title, asset, show_currency=True):
    # An index (the benchmark) is quoted in points, so no currency suffix.
    currency = f" {asset['currency']}" if show_currency and asset["currency"] else ""

    print(title)
    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Market       : {asset['market']}")
    print(f"Observations : {asset['observations']}")
    print(f"First close  : {asset['first_close']:.2f}{currency} ({asset['start_date']})")
    print(f"Last close   : {asset['last_close']:.2f}{currency} ({asset['end_date']})")
    print(f"Period return: {asset['period_return']:+.2f}%")


def print_market_snapshot(snapshot):
    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print(f"Data source  : {snapshot['provider']}")
    print(f"Period       : {snapshot['lookback']}")
    print(f"Interval     : {snapshot['interval']}")
    print(f"Common period: {instrument['start_date']} -> {instrument['end_date']}")
    print()
    print_asset("Instrument", instrument)
    print()
    print_asset("Benchmark", benchmark, show_currency=False)
    print()
    print("Performance comparison")
    print(f"Common dates        : {instrument['observations']}")
    print(
        f"Relative performance: {instrument['ticker']} vs {benchmark['ticker']} "
        f"{snapshot['relative_performance']:+.2f} percentage points"
    )
    print()
    print("Base 100 comparison")
    for series in (snapshot["instrument_base_100"], snapshot["benchmark_base_100"]):
        first, last = series[0], series[-1]
        print(f"{first['ticker']}: {first['value']:.2f} -> {last['value']:.2f}")


def main():
    try:
        snapshot = build_market_snapshot()
    except ValueError as error:
        print(error)
        sys.exit(1)

    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
