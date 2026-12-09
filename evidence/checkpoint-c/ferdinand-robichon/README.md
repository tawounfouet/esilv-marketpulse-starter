# Checkpoint C

Status: COMPLETE

## Student

- Name: Ferdinand Robichon
- GitHub: @Ferdinand-robichon

## Contribution

- Branches: `feature/market-snapshot-cli`, `feature/dash-dashboard`, `feature/release-and-evidence`, `feature/dash-period-benchmark`, `feature/snapshot-consistency-test`
- Main commits:
  - 14d1c9b feat(orchestration): implement build_market_snapshot and cli summary
  - acb495e feat(dashboard): implement plotly dash web interface with dark mode
  - d18ef66 chore(release): add CI workflow, run script and pinned requirements
  - f36c282 feat(dashboard): add observed period card and benchmark visibility toggle
  - 3e0f3b4 test(snapshot): add TD12 CLI / Dash consistency check
- Pull Requests: #9, #10, #11, #15, #16

## Work completed

Built the shared market snapshot in `src/main.py` (`build_market_snapshot()`),
used by both the terminal output and the Dash dashboard without any new
acquisition or financial calculation in Dash.

Dashboard (`src/dashboard.py`): header with provider, lookback and interval,
four KPI cards (instrument return, benchmark return, relative performance,
observed period), base 100 chart, dark / light theme button kept outside the
rebuilt header, and a checkbox to show or hide the benchmark.

Release: CI workflow, `scripts/run.sh`, pinned `requirements.txt`, and
`tests/validate_snapshot_consistency.py`, which checks common dates, base 100
origin, relative performance and that the chart traces match the snapshot.

Provider mode used: `APPROVED_SAMPLE` (authorized teaching fallback, not LIVE
Bloomberg).

Results: AAPL +6.48 %, SP500 +2.15 %, relative performance +4.33 pts,
21 common dates from 2026-09-01 to 2026-09-30.

## Main difficulty

The theme button was first rendered inside the header that the callback
rebuilds, so its click counter could be reset. It was moved to a stable part
of the layout, and the callback now also returns its label and style.

## Evidence

- 01_final_market_data.png : `python src/main.py`, provider mode `Bloomberg stage - APPROVED_SAMPLE`
- 02_dash_dashboard.png : `python src/dashboard.py`, instrument, benchmark, period, KPI cards and base 100 chart
- 03_final_pull_request.png : PR #10 `feature/dash-dashboard` -> `main`, merged
- 04_reproducible_run.png : fresh `git clone`, venv, `pip install -r requirements.txt`, TD07 + TD10 checks, `python src/main.py`
