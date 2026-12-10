
from pathlib import Path
import json


DATA_DIR = Path("data/sample")

BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index"
}


def fetch_raw_bloomberg_history(identifier):

    with open(
        DATA_DIR / "bloomberg_reference_sample.json",
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    if data["access_mode"] != "approved_sample":
        raise ValueError("Expected APPROVED_SAMPLE data.")

    for series in data["series"]:

        if series["provider_identifier"] == identifier:
            return series

    raise ValueError(f"No data found for {identifier}")


def normalize_bloomberg_history(raw_data, canonical_ticker):

    rows = []

    for observation in raw_data:

        rows.append({
            "date": observation["observation_date"],
            "ticker": canonical_ticker,
            "open": float(observation["open_value"]),
            "high": float(observation["high_value"]),
            "low": float(observation["low_value"]),
            "close": float(observation["close_value"]),
            "volume": int(observation["volume_value"])
        })

    return rows


def fetch_bloomberg_prices(canonical_ticker):

    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]

    raw_data = fetch_raw_bloomberg_history(identifier)

    if raw_data["canonical_ticker"] != canonical_ticker:
        raise ValueError("Canonical ticker mismatch.")

    rows = normalize_bloomberg_history(
        raw_data["observations"],
        raw_data["canonical_ticker"]
    )

    if not rows:
        raise ValueError(f"No observations for {canonical_ticker}")

    return rows
