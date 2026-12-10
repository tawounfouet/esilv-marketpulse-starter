from pathlib import Path
import json

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import fetch_bloomberg_prices, provider_label


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"

# These values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot():
    """Shared application result consumed by the terminal and the dashboard.

    Contract: docs/12_MARKETPULSE_APPLICATION_SNAPSHOT_CONTRACT.md
    No formula is implemented here: everything comes from the provider
    and from the provider-neutral analytics module.
    """
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = fetch_bloomberg_prices(instrument["ticker"])
    benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"])

    aligned_instrument, aligned_benchmark = align_series(instrument_prices, benchmark_prices)
    if not aligned_instrument:
        raise ValueError("No common dates between instrument and benchmark.")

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
            instrument_return, benchmark_return
        ),
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def main():
    snapshot = build_market_snapshot()
    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]
    instrument_base_100 = snapshot["instrument_base_100"]
    benchmark_base_100 = snapshot["benchmark_base_100"]

    print("=== MarketPulse ===")
    print()
    print("Provider")
    print(snapshot["provider"])
    print()
    print(f"Instrument : {instrument['ticker']} - {instrument['name']}")
    print(f"Benchmark  : {benchmark['name']}")
    print(f"Period     : {snapshot['lookback']}")
    print(f"Interval   : {snapshot['interval']}")
    print(f"Common dates : {len(instrument_base_100)} "
          f"({instrument_base_100[0]['date']} -> {instrument_base_100[-1]['date']})")
    print()
    print("Performance")
    print(f"Instrument return : {snapshot['instrument_return']:+.2f}%")
    print(f"Benchmark return  : {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Relative performance")
    print(f"{instrument['ticker']} vs {benchmark['ticker']} : "
          f"{snapshot['relative_performance']:+.2f} percentage points")
    print()
    print("Base 100 (last value)")
    print(f"{instrument['ticker']} : {instrument_base_100[-1]['value']:.2f}")
    print(f"{benchmark['ticker']} : {benchmark_base_100[-1]['value']:.2f}")


if __name__ == "__main__":
    main()
