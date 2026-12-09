# Checkpoint C - 34m0r

Status: COMPLETE

- `01_final_market_data.png` : `python src/main.py`, provider mode `Bloomberg stage - APPROVED_SAMPLE` (not LIVE Bloomberg)
- `02_dash_dashboard.png` : `python src/dashboard.py` from a fresh clone of `main` (after PR #18), provider, lookback, interval, benchmark checkbox, theme button, instrument / benchmark / relative performance cards, observed period (21 common dates, 2026-09-01 -> 2026-09-30), base 100 chart
- `03_final_pull_request.png` : reviewed and merged pull request
- `04_reproducible_run.png` : fresh `git clone` of `main` (05ec38d), venv, `pip install -r requirements.txt`, TD10 / TD11 / TD12 checks, `python src/main.py`

Results: AAPL +6.48 %, SP500 +2.15 %, relative performance +4.33 pts.

Contribution: PR #18 `feature/snapshot-min-dates`, `build_market_snapshot()` refuses a comparison with fewer than 2 common dates, with `tests/validate_snapshot_min_dates.py`.
