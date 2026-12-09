# Checkpoint C — Romain Duale

## Student

- Name: Romain Duale
- GitHub: [@romainduale](https://github.com/romainduale)

## Contribution and integration status

- Pull Request #11: Bloomberg provider implementation by `@romainduale`
  (merged into `main`).
- Pull Request #16: market snapshot and Dash integration (open, not merged).
- The Checkpoint C integration was validated locally from Pull Request #16 at
  commit `ebe1e67`; no local merge into `main` was performed.

## Work completed

- Verified the final AAPL/SP500 market snapshot for one month at Daily
  frequency.
- Verified the Dash KPI cards and normalized base-100 comparison chart.
- Reproduced the CLI and dashboard from a fresh clone of the Pull Request #16
  branch.
- Kept the provider label truthful: all captured Bloomberg-stage executions use
  `APPROVED_SAMPLE`, not `LIVE`.

## Evidence

- `01_final_market_data.png` — final AAPL/SP500 output in
  `APPROVED_SAMPLE` mode.
- `02_dash_dashboard.png` — running local Dash dashboard.
- `03_final_pull_request.png` — merged personal Pull Request #11.
- `04_reproducible_run.png` — fresh-clone install, CLI run, dependency check,
  and Dash HTTP validation.

## Remaining project status

The dashboard and final snapshot are present on open Pull Request #16 rather
than on `main`. The evidence therefore records a validated integration candidate,
not a completed merge.
