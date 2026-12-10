from pathlib import Path
import json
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
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
MIN_COMMON_SESSIONS = 2


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot():
    """
    Build the shared MarketPulse snapshot consumed by the terminal (main.py)
    and the dashboard (dashboard.py). See
    labs/12_MARKETPULSE_APPLICATION_SNAPSHOT_CONTRACT.md.
    """
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = fetch_bloomberg_prices(instrument["ticker"])
    benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"])

    aligned_instrument, aligned_benchmark = align_series(instrument_prices, benchmark_prices)

    if len(aligned_instrument) < MIN_COMMON_SESSIONS:
        raise ValueError(
            f"Insufficient data: {len(aligned_instrument)} common session(s) "
            f"between {instrument['ticker']} and {benchmark['ticker']} "
            f"(at least {MIN_COMMON_SESSIONS} required to compute returns)."
        )

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)

    return {
        "provider": provider_label(),
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {"ticker": instrument["ticker"], "name": instrument["name"]},
        "benchmark": {"ticker": benchmark["ticker"], "name": benchmark["name"]},
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(
            instrument_return,
            benchmark_return,
        ),
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def main():
    try:
        snapshot = build_market_snapshot()
    except ValueError as error:
        print(error)
        sys.exit(1)

    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]
    base_100 = snapshot["instrument_base_100"]

    print("Provider")
    print(snapshot["provider"])
    print()
    print("Market configuration")
    print(f"Instrument    : {instrument['ticker']} - {instrument['name']}")
    print(f"Benchmark     : {benchmark['name']}")
    print(f"Period        : {snapshot['lookback']}")
    print(f"Interval      : {snapshot['interval']}")
    print(f"Common period : {base_100[0]['date']} -> {base_100[-1]['date']}")
    print()
    print(f"Instrument return : {snapshot['instrument_return']:+.2f}%")
    print(f"Benchmark return  : {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Relative performance")
    print(
        f"{instrument['ticker']} vs {benchmark['ticker']} : "
        f"{snapshot['relative_performance']:+.2f} percentage points"
    )
    print()
    print("Base 100 comparison")
    for series in (snapshot["instrument_base_100"], snapshot["benchmark_base_100"]):
        first, last = series[0], series[-1]
        print(f"{first['ticker']}: {first['value']:.2f} -> {last['value']:.2f}")


if __name__ == "__main__":
    main()
