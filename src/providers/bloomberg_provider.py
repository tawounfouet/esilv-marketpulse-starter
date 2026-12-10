"""Bloomberg-stage provider for MarketPulse.

Mapping source: docs/BLOOMBERG_FIELD_MAPPING.md (TD09).

Responsibilities:
- Bloomberg identifier handling (canonical ticker -> Bloomberg identifier);
- authorized raw input boundary (LIVE or APPROVED_SAMPLE);
- normalization to MarketPulse canonical rows.

Provider identifiers never leave this module: the rows returned by
fetch_bloomberg_prices() always carry the canonical tickers AAPL / SP500.
"""

import json
from pathlib import Path

# Must match docs/BLOOMBERG_FIELD_MAPPING.md. No LIVE environment was available,
# so the authorized mode is the instructor-approved fallback fixture.
ACCESS_MODE = "APPROVED_SAMPLE"  # or "LIVE"

BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

REPO_ROOT = Path(__file__).resolve().parents[2]
REFERENCE_SAMPLE = REPO_ROOT / "data" / "sample" / "bloomberg_reference_sample.json"


# ---- APPROVED_SAMPLE path -------------------------------------------------

def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    """Load the instructor-approved fallback fixture."""
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    """Return the fixture series whose provider_identifier matches."""
    for series in payload["series"]:
        if series["provider_identifier"] == provider_identifier:
            return series
    raise ValueError(f"Approved Bloomberg-stage series not found: {provider_identifier}")


def normalize_reference_series(series):
    """Teaching wrapper keys -> canonical keys.

    observation_date / open_value / ... are teaching wrapper keys,
    NOT Bloomberg field mnemonics.
    """
    rows = [
        {
            "date": obs["observation_date"],
            "ticker": series["canonical_ticker"],
            "open": float(obs["open_value"]),
            "high": float(obs["high_value"]),
            "low": float(obs["low_value"]),
            "close": float(obs["close_value"]),
            "volume": int(obs["volume_value"]),
        }
        for obs in series["observations"]
    ]
    if not rows:
        raise ValueError(f"Empty Bloomberg-stage series: {series['provider_identifier']}")
    return rows


# ---- LIVE path: body supplied or demonstrated by the instructor -----------

def fetch_raw_bloomberg_history(identifier, start_date, end_date):
    """Raw LIVE acquisition boundary.

    Only the instructor-approved classroom mechanism belongs here.
    Never replace this with a guessed internet package or connector.
    """
    raise NotImplementedError(
        "Bloomberg LIVE access is not available: use ACCESS_MODE = 'APPROVED_SAMPLE'."
    )


def normalize_bloomberg_history(raw_data, canonical_ticker):
    """LIVE normalization.

    Must use ONLY the field names recorded in docs/BLOOMBERG_FIELD_MAPPING.md.
    No LIVE field was observed during TD09, so no field name is defined here.
    """
    raise NotImplementedError(
        "No observed Bloomberg LIVE field mapping is documented yet."
    )


# ---- Public entry point ----------------------------------------------------

def fetch_bloomberg_prices(canonical_ticker):
    """Return canonical rows for AAPL or SP500 from the Bloomberg stage."""
    if canonical_ticker not in BLOOMBERG_IDENTIFIERS:
        raise ValueError(f"Unsupported canonical ticker for Bloomberg: {canonical_ticker}")

    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]

    if ACCESS_MODE == "APPROVED_SAMPLE":
        series = find_reference_series(load_bloomberg_reference_sample(), identifier)
        if series["canonical_ticker"] != canonical_ticker:
            raise ValueError(f"Sample ticker mismatch for {identifier}")
        return normalize_reference_series(series)

    # LIVE: the instructor defines the 1-month window for the classroom environment.
    raw_data = fetch_raw_bloomberg_history(identifier, start_date=None, end_date=None)
    return normalize_bloomberg_history(raw_data, canonical_ticker)


def provider_label():
    """Honest provider label, including the access mode."""
    if ACCESS_MODE == "LIVE":
        return "Bloomberg - LIVE"
    return "Bloomberg stage - APPROVED_SAMPLE"
