
from pathlib import Path
import csv
import json

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance
)

from providers.yahoo_provider import fetch_yahoo_prices


DATA_DIR = Path("data/sample")

LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"

PERIOD = "1mo"
INTERVAL = "1d"

YAHOO_SYMBOLS = {
    "AAPL": "AAPL",
    "SP500": "^GSPC"
}


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def normalize_price_row(row):
    return {
        "date": row["date"],
        "ticker": row["ticker"],
        "open": float(row["open"]),
        "high": float(row["high"]),
        "low": float(row["low"]),
        "close": float(row["close"]),
        "volume": int(row["volume"])
    }


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def get_first_date(prices):
    return prices[0]["date"]


def get_last_date(prices):
    return prices[-1]["date"]


def get_first_close(prices):
    return float(prices[0]["close"])


def get_last_close(prices):
    return float(prices[-1]["close"])


def display_market_summary(asset, prices, show_currency=True):

    currency = ""

    if show_currency:
        currency = f" {asset['currency']}"

    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Observations : {len(prices)}")

    print(f"First date   : {get_first_date(prices)}")
    print(f"Last date    : {get_last_date(prices)}")

    print(f"First close  : {get_first_close(prices):.2f}{currency}")
    print(f"Last close   : {get_last_close(prices):.2f}{currency}")


def main():

    instruments = load_instruments()

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_ticker = instrument["ticker"]
    benchmark_ticker = benchmark["ticker"]

  

    instrument_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS[instrument_ticker],
        canonical_ticker=instrument_ticker,
        period=PERIOD,
        interval=INTERVAL
    )

    benchmark_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS[benchmark_ticker],
        canonical_ticker=benchmark_ticker,
        period=PERIOD,
        interval=INTERVAL
    )

    

    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices,
        benchmark_prices
    )

    if not aligned_instrument or not aligned_benchmark:
        print("Error: no common observation dates.")
        return


    instrument_return = calculate_period_return(
        aligned_instrument
    )

    benchmark_return = calculate_period_return(
        aligned_benchmark
    )

 

    relative_performance = calculate_relative_performance(
        instrument_return,
        benchmark_return
    )


    instrument_base_100 = calculate_base_100(
        aligned_instrument
    )

    benchmark_base_100 = calculate_base_100(
        aligned_benchmark
    )

   

    print("=== MarketPulse ===")
    print()

    print("Provider")
    print("Yahoo Finance via yfinance")
    print()

    print("Market configuration")
    print(f"Instrument : {instrument_ticker} - {instrument['name']}")
    print(f"Benchmark  : {benchmark_ticker} - {benchmark['name']}")
    print(f"Period     : {LOOKBACK_LABEL}")
    print(f"Interval   : {INTERVAL_LABEL}")
    print()

    print("Instrument")

    display_market_summary(
        instrument,
        aligned_instrument
    )

    print(f"Period return : {instrument_return:.2f}%")
    print()

    print("Benchmark")

    display_market_summary(
        benchmark,
        aligned_benchmark,
        show_currency=False
    )

    print(f"Period return : {benchmark_return:.2f}%")
    print()

    print("Relative performance")

    print(
        f"{instrument_ticker} vs {benchmark_ticker} : "
        f"{relative_performance:+.2f} percentage points"
    )

    print()

    print("Base 100")

    print(
        f"{instrument_ticker} : "
        f"{instrument_base_100[0]['value']:.2f} -> "
        f"{instrument_base_100[-1]['value']:.2f}"
    )

    print(
        f"{benchmark_ticker} : "
        f"{benchmark_base_100[0]['value']:.2f} -> "
        f"{benchmark_base_100[-1]['value']:.2f}"
    )


if __name__ == "__main__":
    main()
