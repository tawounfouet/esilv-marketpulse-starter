# Checkpoint B

## Student

- Name: Gabriel Edmond
- GitHub: @GabEdm974

## Contribution

- Branches: `gabriel-edmond`, `docs/bloomberg-mapping`
- Main commits:
  - `3fdbd1e` — feat: rename last price label to latest closing price
  - `cc5fe7e` — docs: map Bloomberg stage to MarketPulse
  - `eb8319a` — fix: address review feedback on Bloomberg mapping
- Pull Requests:
  - #5 `gabriel-edmond` -> `main` (merged)
  - #10 `docs/bloomberg-mapping` -> `main` (merged, reviewed by @ClemRo998 and @JohannCFi)
- Reviewed Pull Request: #8 `feature/bloomberg-provider` by @JohannCFi
- Merged Pull Request: #6 `feature/yahoo-provider` by Paul Gouret

## Work completed

Documented how the Bloomberg stage maps onto the MarketPulse data model
(`docs/BLOOMBERG_FIELD_MAPPING.md`): access mode (APPROVED_SAMPLE),
instrument and benchmark identifiers (`AAPL US Equity`, `SPX Index`),
field mapping to the canonical rows (date, ticker, open, high, low, close, volume),
validation against the expected reference file, and the handoff to TD10
(`src/providers/bloomberg_provider.py`, PR #8).

Ran the Yahoo Finance provider (`src/providers/yahoo_provider.py`) for the
CORE pair AAPL + S&P 500 (`^GSPC`) with the same lookback and interval
(1 month, Daily).

## Main difficulty

Taking review feedback into account: my first version of the mapping
referenced an instructor document that is not in the team repository.
I replaced it with an external reference note and added the TD10 target
file to the handoff, then updated the same Pull Request (#10).

## Evidence

| File | Status |
|---|---|
| `01_pull_request.png` | present |
| `02_code_review.png` | present |
| `03_yahoo_market_data.png` | present |
| `04_instrument_benchmark.png` | present |
