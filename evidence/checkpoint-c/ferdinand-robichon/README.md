# Checkpoint C - Ferdinand-robichon

Status: COMPLETE

- `01_final_market_data.png` : `python src/main.py`, provider mode `Bloomberg stage - APPROVED_SAMPLE` (not LIVE Bloomberg)
- `02_dash_dashboard.png` : `python src/dashboard.py` (after PR #15), instrument, benchmark, lookback, interval, returns, relative performance, observed period (21 common dates, 2026-09-01 -> 2026-09-30), benchmark checkbox, base 100 chart
- `03_final_pull_request.png` : PR #10 `feature/dash-dashboard` -> `main`, merged
- `04_reproducible_run.png` : fresh `git clone`, venv, `pip install -r requirements.txt`, TD07 + TD10 checks, `python src/main.py`

Results: AAPL +6.48 %, SP500 +2.15 %, relative performance +4.33 pts.
