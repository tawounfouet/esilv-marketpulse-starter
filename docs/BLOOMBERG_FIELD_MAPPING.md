# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

- Source: `data/sample/bloomberg_reference_sample.json`
- Instructor reference: `docs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md`
- Expected canonical reference: `data/sample/bloomberg_reference_expected.json`
- Live connectivity: not demonstrated.

The sample contains illustrative teaching values.
It is not certified Bloomberg historical data.

## Bloomberg role in MarketPulse

Bloomberg represents the professional market-data stage
of MarketPulse.

The provider changes, but the canonical data model
and the analytical layer remain unchanged.

MarketPulse continues to support:

- One instrument
- One benchmark
- One month of data
- Daily observations
- Canonical rows
- Shared analytics

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

## Provider identifier comparison

| Canonical ticker | Yahoo Finance | Bloomberg |
|---|---|---|
| AAPL | AAPL | AAPL US Equity |
| SP500 | ^GSPC | SPX Index |

Provider-specific identifiers must not be passed
to the analytical layer.

## Input structure

The approved sample is a JSON object containing
metadata and a series array.

Each series contains:

- role
- canonical_ticker
- provider_identifier
- observations

Each observation contains:

- observation_date
- open_value
- high_value
- low_value
- close_value
- volume_value

## Instrument inspection

- Role: instrument
- Provider identifier: AAPL US Equity
- Canonical ticker: AAPL
- Number of observations: 21
- Start date: 2026-09-01
- End date: 2026-09-30
- Date representation: YYYY-MM-DD
- Missing fields: None
- Null values: None

Example observation:

```json
{
    "observation_date": "2026-09-01",
    "open_value": 249.2,
    "high_value": 251.5,
    "low_value": 248,
    "close_value": 250,
    "volume_value": 38000000
}
```

## Benchmark inspection

- Role: benchmark
- Provider identifier: SPX Index
- Canonical ticker: SP500
- Number of observations: 21
- Start date: 2026-09-01
- End date: 2026-09-30
- Date representation: YYYY-MM-DD
- Missing fields: None
- Null values: None
- Volume: 0 for all observations

Example observation:

```json
{
    "observation_date": "2026-09-01",
    "open_value": 6592,
    "high_value": 6615,
    "low_value": 6580,
    "close_value": 6600,
    "volume_value": 0
}
```

## Field mapping

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | observation_date | YYYY-MM-DD string |
| ticker | Application mapping using canonical_ticker | AAPL or SP500 |
| open | open_value | Numeric teaching wrapper key |
| high | high_value | Numeric teaching wrapper key |
| low | low_value | Numeric teaching wrapper key |
| close | close_value | Numeric teaching wrapper key |
| volume | volume_value | Numeric teaching wrapper key; preserve zero |

The observation fields are located in the
`series[].observations[]` array of
`data/sample/bloomberg_reference_sample.json`.

The canonical ticker is located at the series level
in `series[].canonical_ticker`.

Teaching wrapper key != Bloomberg LIVE field mnemonic.

No unverified Bloomberg LIVE field names are used.

## Canonical ticker preservation

The canonical ticker must remain AAPL for the
instrument and SP500 for the benchmark.

The Bloomberg identifiers AAPL US Equity and
SPX Index are used only at the provider boundary.

The analytical layer remains provider-neutral.

### Expected canonical instrument row

```json
{
    "date": "2026-09-01",
    "ticker": "AAPL",
    "open": 249.2,
    "high": 251.5,
    "low": 248,
    "close": 250,
    "volume": 38000000
}
```

### Expected canonical benchmark row

```json
{
    "date": "2026-09-01",
    "ticker": "SP500",
    "open": 6592,
    "high": 6615,
    "low": 6580,
    "close": 6600,
    "volume": 0
}
```

## Missing fields and validation

- Total number of observations: 42.
- Instrument observations: 21.
- Benchmark observations: 21.
- All required observation fields are present.
- No missing fields were observed.
- No null values were observed.
- All dates use the YYYY-MM-DD format.
- All OHLC and volume values are numeric.
- All benchmark volume values are equal to zero.
- Zero is not a missing value and must be preserved.
- All 42 mapped rows match the expected canonical
  reference.

This validation confirms the approved sample mapping
contract only.

It does not demonstrate live Bloomberg connectivity.

## TD10 handoff

- Access mode: APPROVED_SAMPLE.
- Instrument identifier: AAPL US Equity.
- Instrument canonical ticker: AAPL.
- Benchmark identifier: SPX Index.
- Benchmark canonical ticker: SP500.
- Date representation: YYYY-MM-DD.
- Input structure: JSON object containing a series
  array with metadata and observations.
- Missing fields: None.
- Special normalization notes:
  - Preserve canonical tickers AAPL and SP500.
  - Map teaching wrapper keys to canonical fields.
  - Preserve numeric values.
  - Preserve benchmark volume equal to zero.
  - Keep provider-specific identifiers outside
    the analytical layer.
- Expected canonical reference:
  `data/sample/bloomberg_reference_expected.json`.

TD10 will implement the Bloomberg provider
normalization using this mapping contract.

TD09 does not implement bloomberg_provider.py
and does not demonstrate live Bloomberg connectivity.

## Provider boundary

    Bloomberg-stage input
            |
            v
    TD10 provider normalization
            |
            v
    Canonical rows
            |
            v
    analytics.py

Bloomberg-specific identifiers disappear during
provider normalization.

The existing analytical layer remains unchanged.