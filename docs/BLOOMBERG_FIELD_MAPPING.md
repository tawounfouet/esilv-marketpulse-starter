# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

```text
Source:
data/sample/bloomberg_reference_sample.json

Reference:
docs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
(labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md in the starter repository;
the wrapper-key mapping below is the one given in the TD09 statement and the TD08-TD12 handbook)

Expected canonical reference:
data/sample/bloomberg_reference_expected.json

Live connectivity:
not demonstrated
```

No instructor-approved Bloomberg LIVE environment was available for this team.
The mapping below is therefore based only on the instructor-approved fallback fixture.
This document must never be presented as proof of live Bloomberg connectivity.

The fixture metadata confirms it:

```text
sample_kind              = instructor_approved_fallback_fixture
provider_stage           = bloomberg
access_mode              = approved_sample
is_live_bloomberg_output = false
```

## Bloomberg role in MarketPulse

```text
CSV        -> local teaching data
Yahoo      -> accessible remote data
Bloomberg  -> professional market-data stage
```

The provider changes, the business model does not:
1 instrument + 1 benchmark + 1 month + Daily + canonical rows + shared analytics.
Bloomberg-specific work stops at the provider boundary (`src/providers/`).

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

Identifier comparison across providers (optional 3):

| Canonical | CSV | Yahoo | Bloomberg |
|---|---|---|---|
| AAPL | AAPL | AAPL | AAPL US Equity |
| SP500 | SP500 | ^GSPC | SPX Index |

```text
provider identifier  !=  canonical ticker
```

`analytics.py` only ever receives `AAPL` and `SP500`.

## Inspected inputs

Inspection command:

```bash
python -m json.tool data/sample/bloomberg_reference_sample.json | head -40
```

### Instrument input - AAPL US Equity

| Item | Observation |
|---|---|
| Series role | `instrument` |
| provider_identifier | `AAPL US Equity` |
| canonical_ticker | `AAPL` |
| Date representation | string `YYYY-MM-DD` in `observation_date` |
| Available keys | `observation_date`, `open_value`, `high_value`, `low_value`, `close_value`, `volume_value` |
| Data structure | `payload["series"][i]["observations"]` = list of flat JSON objects, one per trading day |
| Observations | 21 (2026-09-01 -> 2026-09-30, trading days only) |
| Missing values | none |

### Benchmark input - SPX Index

| Item | Observation |
|---|---|
| Series role | `benchmark` |
| provider_identifier | `SPX Index` |
| canonical_ticker | `SP500` |
| Date representation | string `YYYY-MM-DD` in `observation_date` |
| Available keys | `observation_date`, `open_value`, `high_value`, `low_value`, `close_value`, `volume_value` |
| Data structure | same structure as the instrument series |
| Observations | 21 (2026-09-01 -> 2026-09-30), same dates as AAPL |
| Missing values | none; `volume_value` is always `0` (an index has no traded volume) |

## Field mapping

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | `observation_date` | teaching wrapper key - already `YYYY-MM-DD`, kept as string |
| ticker | application mapping | `canonical_ticker` of the series: AAPL or SP500 (never `AAPL US Equity` / `SPX Index`) |
| open | `open_value` | teaching wrapper key - cast to `float` |
| high | `high_value` | teaching wrapper key - cast to `float` |
| low | `low_value` | teaching wrapper key - cast to `float` |
| close | `close_value` | teaching wrapper key - cast to `float` |
| volume | `volume_value` | teaching wrapper key - cast to `int`; `0` for SPX Index |

Important:

```text
teaching wrapper key
!=
Bloomberg LIVE field mnemonic
```

`observation_date`, `open_value`, `high_value`, `low_value`, `close_value` and `volume_value`
are keys of the teaching fixture only. They are not Bloomberg field names and must not be
reused as LIVE field names. No Bloomberg field mnemonic was observed during this session,
so none is listed here (no invented field name).

## Canonical target rows

TD10 must produce rows with exactly these keys and types:

```python
{
    "date": "2026-09-01",   # str
    "ticker": "SP500",      # str, canonical
    "open": 6592.0,         # float
    "high": 6615.0,         # float
    "low": 6580.0,          # float
    "close": 6600.0,        # float
    "volume": 0,            # int
}
```

## Provider boundary (optional 4)

```text
Bloomberg-stage input  (AAPL US Equity / SPX Index, wrapper keys)
        |
        v
TD10 provider normalization   <- provider identifiers disappear here
        |
        v
canonical rows  (AAPL / SP500, date/ticker/open/high/low/close/volume)
        |
        v
analytics.py  (align_series, period return, base 100, relative performance)
```

## TD10 handoff

- Access mode: APPROVED_SAMPLE (live connectivity not demonstrated)
- Instrument identifier: `AAPL US Equity` -> canonical `AAPL`
- Benchmark identifier: `SPX Index` -> canonical `SP500`
- Date representation: string `YYYY-MM-DD` (`observation_date`), no conversion needed
- Input structure: JSON object with `series` list; each series has `role`, `canonical_ticker`, `provider_identifier`, `observations` (list of flat objects)
- Missing fields: none in the fixture; SPX Index volume is `0` by construction
- Special normalization notes:
  - select the series by `provider_identifier`, then check that its `canonical_ticker` matches the requested canonical ticker;
  - assign `ticker` from `canonical_ticker`, never from the Bloomberg identifier;
  - cast prices to `float` and volume to `int`;
  - keep `BLOOMBERG_IDENTIFIERS` inside `src/providers/bloomberg_provider.py`;
  - the LIVE path (`fetch_raw_bloomberg_history`) stays `NotImplementedError` until an instructor-approved mechanism exists.
- Expected canonical reference: `data/sample/bloomberg_reference_expected.json` (42 rows: 21 AAPL then 21 SP500)

## Validation (Part 10)

```text
[x] access mode is explicit (APPROVED_SAMPLE)
[x] instrument mapping is documented (AAPL -> AAPL US Equity)
[x] benchmark mapping is documented (SP500 -> SPX Index)
[x] field source is identifiable
[x] canonical tickers remain AAPL and SP500
[x] no LIVE field invented (no LIVE session)
[x] APPROVED_SAMPLE wrapper keys are labelled as teaching keys
[x] missing fields are documented honestly
[x] no credential appears
[x] TD10 handoff is present
```
