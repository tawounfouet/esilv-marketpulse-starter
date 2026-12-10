"""Build and display the MarketPulse comparison."""

import json
from pathlib import Path

if __package__:
    from . import analytics
    from .providers import bloomberg_provider
else:
    import analytics
    from providers import bloomberg_provider


DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "sample"
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    """Load the canonical instrument and benchmark descriptions."""
    with (DATA_DIR / "instruments.json").open(encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot():
    """Return the shared TD11 snapshot and the raw rows for the CLI summary.

    The provider label includes the actual access mode so both views show it.
    """
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    prices = bloomberg_provider.load_bloomberg_prices(
        instrument["ticker"], benchmark["ticker"]
    )
    instrument_prices = prices[instrument["ticker"]]
    benchmark_prices = prices[benchmark["ticker"]]
    aligned_instrument, aligned_benchmark = analytics.align_series(
        instrument_prices, benchmark_prices
    )
    if not aligned_instrument:
        raise ValueError("No common observation dates for instrument and benchmark.")

    instrument_return = analytics.calculate_period_return(aligned_instrument)
    benchmark_return = analytics.calculate_period_return(aligned_benchmark)

    return {
        "provider": bloomberg_provider.PROVIDER_LABEL,
        "access_mode": bloomberg_provider.ACCESS_MODE,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_prices": instrument_prices,
        "benchmark_prices": benchmark_prices,
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": analytics.calculate_relative_performance(
            instrument_return, benchmark_return
        ),
        "instrument_base_100": analytics.calculate_base_100(aligned_instrument),
        "benchmark_base_100": analytics.calculate_base_100(aligned_benchmark),
    }


def print_market_snapshot(snapshot):
    """Display market data and shared comparison metrics in the terminal."""
    print("=== MarketPulse ===")
    print(f"Provider  : {snapshot['provider']}")
    print(f"Lookback  : {snapshot['lookback']}")
    print(f"Interval  : {snapshot['interval']}")

    for role in ("instrument", "benchmark"):
        market = snapshot[role]
        prices = snapshot[f"{role}_prices"]
        print()
        print(role.capitalize())
        print(f"{market['ticker']} - {market['name']}")
        print(f"Observations : {len(prices)}")
        print(f"Date range   : {prices[0]['date']} to {prices[-1]['date']}")
        print(f"Last close   : {prices[-1]['close']:.2f} {market['currency']}")

    base_100 = snapshot["instrument_base_100"]
    print()
    print("Comparison on common dates")
    print(f"Aligned sessions : {len(base_100)}")
    print(f"Common date range: {base_100[0]['date']} to {base_100[-1]['date']}")
    for role in ("instrument", "benchmark"):
        ticker = snapshot[role]["ticker"]
        period_return = snapshot[f"{role}_return"]
        print(f"{ticker} period return : {period_return:+.2f}%")
    print(
        f"Relative performance : {snapshot['relative_performance']:+.2f} "
        "percentage points"
    )

    print()
    print("Base 100")
    for role in ("instrument", "benchmark"):
        ticker = snapshot[role]["ticker"]
        series = snapshot[f"{role}_base_100"]
        print(f"{ticker}: {series[0]['value']:.2f} -> {series[-1]['value']:.2f}")


def main():
    print_market_snapshot(build_market_snapshot())


if __name__ == "__main__":
    main()
