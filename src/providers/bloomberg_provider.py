from pathlib import Path
import json

# Must match docs/BLOOMBERG_FIELD_MAPPING.md ("APPROVED_SAMPLE" or "LIVE").
ACCESS_MODE = "APPROVED_SAMPLE"

# Resolved from this file's location (src/providers/), so it works
# whatever the current working directory is.
REPO_ROOT = Path(__file__).resolve().parents[2]
REFERENCE_SAMPLE_PATH = REPO_ROOT / "data" / "sample" / "bloomberg_reference_sample.json"


def get_reference_sample_path():
    return REFERENCE_SAMPLE_PATH


BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

def load_bloomberg_reference_sample(path=None):
    """Load the approved sample JSON payload."""
    target_path = Path(path) if path else get_reference_sample_path()
    with open(target_path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    """Find the series matching a specific Bloomberg identifier."""
    for series in payload.get("series", []):
        if series.get("provider_identifier") == provider_identifier:
            return series

    raise ValueError(
        f"Approved Bloomberg series not found for identifier: {provider_identifier}"
    )


def normalize_reference_series(series):
    """
    Normalize an approved reference series into canonical MarketPulse rows.
    
    Args:
        series (dict): Dictionary with 'canonical_ticker' and 'observations'.
        
    Returns:
        list: Canonical MarketPulse observations.
    """
    canonical_ticker = series["canonical_ticker"]
    rows = []

    for obs in series["observations"]:
        rows.append({
            "date": obs["observation_date"],
            "ticker": canonical_ticker,
            "open": float(obs["open_value"]),
            "high": float(obs["high_value"]),
            "low": float(obs["low_value"]),
            "close": float(obs["close_value"]),
            "volume": int(obs["volume_value"]),
        })

    return rows


# ---- LIVE path: body supplied or demonstrated by the instructor ----
def fetch_raw_bloomberg_history(identifier, start_date=None, end_date=None):
    """Hook for live dealing-room acquisition."""
    raise NotImplementedError(
        "Live Bloomberg connection requires the physical trading room terminal environment."
    )


def normalize_bloomberg_history(raw_data, canonical_ticker):
    """
    Normalize LIVE Bloomberg output into canonical rows.
    Must use ONLY the field names recorded in docs/BLOOMBERG_FIELD_MAPPING.md.
    """
    raise NotImplementedError("No LIVE Bloomberg field was observed (APPROVED_SAMPLE mode).")


# ---- Public entry point ----
def fetch_bloomberg_prices(canonical_ticker):
    """
    Return canonical rows for a canonical ticker ("AAPL" or "SP500"),
    using the access mode set in ACCESS_MODE.
    """
    if canonical_ticker not in BLOOMBERG_IDENTIFIERS:
        raise KeyError(f"Unknown canonical ticker for Bloomberg provider: {canonical_ticker}")

    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]

    if ACCESS_MODE == "APPROVED_SAMPLE":
        series = find_reference_series(load_bloomberg_reference_sample(), identifier)
        if series["canonical_ticker"] != canonical_ticker:
            raise ValueError(f"Sample ticker mismatch for {identifier}")
        return normalize_reference_series(series)

    if ACCESS_MODE == "LIVE":
        raw_data = fetch_raw_bloomberg_history(identifier)
        return normalize_bloomberg_history(raw_data, canonical_ticker)

    raise ValueError(f"Unrecognized Bloomberg access mode: {ACCESS_MODE}")


def provider_label():
    """Honest provider label, including the access mode."""
    if ACCESS_MODE == "LIVE":
        return "Bloomberg - LIVE"
    return "Bloomberg stage - APPROVED_SAMPLE"
