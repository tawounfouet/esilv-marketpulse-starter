# Checkpoint B

Status: COMPLETE

## Student

- Name: Ferdinand Robichon
- GitHub: @Ferdinand-robichon

## Contribution

- Branches: `feature/yahoo-provider`, `feature/yahoo-cli`
- Main commits:
  - 40c6ca1 feat(provider): implement remote yahoo finance data adapter
  - 9884fc1 feat(provider): add fetch_prices_for_ticker using YAHOO_SYMBOL_MAPPING
  - 7c0cde2 feat(provider): add yahoo provider CLI for instrument and benchmark
- Pull Requests: #6 (`feature/yahoo-provider`), #12 (`feature/yahoo-cli`)
- Reviewed Pull Request: #5 by @34m0r (`feature/bloomberg-field-mapping`), approved

## Work completed

Implemented the Yahoo Finance provider in `src/providers/yahoo_provider.py`.
`fetch_yahoo_prices()` downloads the remote data and normalizes it to the
canonical format (`date`, `ticker`, `open`, `high`, `low`, `close`, `volume`).
`fetch_prices_for_ticker()` converts internal tickers to Yahoo symbols with
`YAHOO_SYMBOL_MAPPING` and raises a `ValueError` for an unknown ticker.
AAPL and SP500 are retrieved over the same period (1 month) and interval (daily).

## Main difficulty

The internal benchmark ticker `SP500` does not exist on Yahoo Finance: it had
to be mapped to the symbol `^GSPC` while keeping `SP500` in the normalized rows.

## Evidence

- 01_pull_request.png : PR #6 `feature/yahoo-provider` -> `main`, merged
- 02_code_review.png : my review of PR #5 (Bloomberg field mapping), approved
- 03_yahoo_market_data.png : `python tests/validate_yahoo_provider.py`, real remote Yahoo data (AAPL, SP500, UNKNOWN -> ValueError)
- 04_instrument_benchmark.png : `python src/providers/yahoo_provider.py`, AAPL + SP500 over the same 1 month / daily window
