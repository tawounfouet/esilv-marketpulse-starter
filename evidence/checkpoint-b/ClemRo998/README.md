# Checkpoint B

## Student

- Name: Clément Romano
- GitHub: @ClemRo998

## Contribution

- Branches: `clement-romano`
- Main commits:
  - `b6ea725` — feat: improve MarketPulse output in `src/main.py`
- Pull Requests:
  - `clement-romano` -> `main`
- Reviewed Pull Requests:
  - #7 `feature/analytics` by @JohannCFi
  - #9 `feature/yahoo-requirements` by @JohannCFi
  - #10 `docs/bloomberg-mapping` by @GabEdm974
  - #11 `evidence/checkpoint-b-johann` by @JohannCFi

## Work completed

Improved the MarketPulse output in `src/main.py` and contributed to the review and validation of team members' Pull Requests.

Tested the Yahoo Finance provider and validated the analytics layer, including date alignment, period returns, Base 100 normalization and relative performance between AAPL and the S&P 500 benchmark.

## Main difficulty

Managing concurrent changes during collaborative development: while correcting the Bloomberg mapping documentation, another team member pushed similar changes. This resulted in a rebase conflict, which was resolved by inspecting the remote changes and skipping the redundant local commit.

## Evidence

| File | Status |
|---|---|
| `01_pull_request.png` | present |
| `02_code_review.png` | present |
| `03_yahoo_market_data.png` | present |
| `04_instrument_benchmark.png` | Live Yahoo Finance run of `python src/main.py` on the TD08 completion branch |
