# Checkpoint C

## Student

- Name: Alexandre Omiel
- GitHub: @AlexandreOml

## Contribution (TD09–TD12)

- TD10: completed the Bloomberg stage integration in src/main.py
  (build_market_snapshot(), terminal consumes the snapshot, honest
  APPROVED_SAMPLE label) — PR #13, branch feature/market-snapshot
- TD11: Dash dashboard src/dashboard.py, dash + plotly in
  requirements.txt — PR #14, branch feature/dash-dashboard (reviewed by @nicolfr7)
- TD12: review of the final release PR — PR #__ (to fill)

## Work completed

- build_market_snapshot() returns the 10-key snapshot contract, reused by
  both the terminal and the dashboard (acquire once, calculate once,
  present many times).
- The dashboard only consumes the snapshot: no provider call, no formula
  (isolation grep empty). Terminal and dashboard values match:
  AAPL +6.48%, SP500 +2.15%, relative +4.33 pts.
- Provider shown as "Bloomberg stage - APPROVED_SAMPLE": LIVE Bloomberg
  connectivity was not demonstrated.
- Clean reproducibility test: fresh clone of main in /tmp, new virtual
  environment, pip install -r requirements.txt, python src/main.py OK.

## Main difficulty

The Bloomberg provider had been merged (PR #12) but main.py still ran on
Yahoo: I had to adapt the snapshot to the teammate's provider API
(fetch_bloomberg_prices(ticker, mode=...)) without modifying their file.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png (PR #14)
- 04_reproducible_run.png