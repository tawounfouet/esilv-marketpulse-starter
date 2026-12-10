"""Normalize the approved Bloomberg teaching sample (TD10)."""

import json
from pathlib import Path


ACCESS_MODE = "APPROVED_SAMPLE"
PROVIDER_LABEL = f"Bloomberg stage - {ACCESS_MODE}"
SAMPLE_PATH = (
    Path(__file__).resolve().parents[2]
    / "data" / "sample" / "bloomberg_reference_sample.json"
)
BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}


def load_bloomberg_reference_sample():
    """Load the repository's approved fallback input."""
    with SAMPLE_PATH.open(encoding="utf-8") as file:
        sample = json.load(file)

    if (
        sample.get("access_mode") != "approved_sample"
        or sample.get("is_live_bloomberg_output") is not False
    ):
        raise ValueError("Expected the approved Bloomberg teaching sample.")
    return sample


def normalize_bloomberg_history(observations, canonical_ticker):
    """Convert teaching wrapper fields into canonical market observations."""
    return [
        {
            "date": observation["observation_date"],
            "ticker": canonical_ticker,
            "open": float(observation["open_value"]),
            "high": float(observation["high_value"]),
            "low": float(observation["low_value"]),
            "close": float(observation["close_value"]),
            "volume": int(observation["volume_value"]),
        }
        for observation in observations
    ]


def _get_sample_prices(canonical_ticker, sample):
    """Find the requested series in the loaded sample and normalize it."""
    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]
    for series in sample["series"]:
        if series["provider_identifier"] == identifier:
            if series["canonical_ticker"] != canonical_ticker:
                raise ValueError(f"Unexpected canonical ticker for {identifier}.")
            if not series["observations"]:
                raise ValueError(f"No sample observations for {identifier}.")
            return normalize_bloomberg_history(
                series["observations"], canonical_ticker
            )
    raise ValueError(f"No sample series for {identifier}.")


def load_bloomberg_prices(*canonical_tickers):
    """Load the approved sample once and return rows by canonical ticker."""
    sample = load_bloomberg_reference_sample()
    return {
        ticker: _get_sample_prices(ticker, sample)
        for ticker in canonical_tickers
    }


def fetch_bloomberg_prices(canonical_ticker):
    """Return canonical rows for one ticker using the approved sample."""
    return load_bloomberg_prices(canonical_ticker)[canonical_ticker]
