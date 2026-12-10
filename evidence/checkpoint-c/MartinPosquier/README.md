# Checkpoint C

## Student

- Name: Martin Pasquier
- GitHub: MartinPosquier

## Contribution

| TD | Branch | Commit | Pull Request |
|---|---|---|---|
| TD09 - Bloomberg mapping | `docs/bloomberg-mapping` | `docs: map Bloomberg stage to MarketPulse` | #13 |
| TD10 - Bloomberg provider | `feature/bloomberg-provider` | `feat: add Bloomberg provider boundary` | #14 |
| TD11 - Dash dashboard | `feature/dash-dashboard` | `feat: add MarketPulse Dash dashboard` | #15 |
| TD12 - Final integration | `feature/final-integration` | `chore: prepare MarketPulse final release` | #16 |

- Per-TD evidence logs: `evidence/martin-pasquier/td-09_*.txt` to `td-12_*.txt`

## Work completed

- TD09: `docs/BLOOMBERG_FIELD_MAPPING.md`, mapping contract in APPROVED_SAMPLE mode
  (AAPL -> AAPL US Equity, SP500 -> SPX Index, wrapper keys labelled as teaching keys).
- TD10: `src/providers/bloomberg_provider.py` and `build_market_snapshot()` in `src/main.py`;
  provider rows equal `data/sample/bloomberg_reference_expected.json`; `main.py` is import-safe.
- TD11: `src/dashboard.py`, a static Dash dashboard that only consumes the snapshot
  (context, 3 performance values, base-100 chart); `dash` and `plotly` in `requirements.txt`.
- TD12: release cleanup (tests moved to `tests/`, `providers/__init__.py`), team README,
  clean reproducibility test from a new clone and a new virtual environment.

## Final provider / mode

```text
Bloomberg stage - APPROVED_SAMPLE
```

No Bloomberg LIVE environment was available. The final run uses the instructor-approved
fallback fixture. It is not evidence of live Bloomberg connectivity.

Final results: AAPL +6.48 %, S&P 500 +2.15 %, relative performance +4.33 percentage points.

## Clean environment (04_reproducible_run.png)

- Windows 11, Git Bash, Python 3.14.3
- `git clone -b feature/final-integration ...` into a new folder
- new virtual environment (`python -m venv .venv`, only `pip` installed)
- `python -m pip install -r requirements.txt` -> dash 4.5.2, plotly 7.2.0, yfinance 1.8.0
- `python src/main.py` and `python src/dashboard.py` both succeed (HTTP 200 on port 8050)

01 and 04 are renders of the real terminal output captured during the runs
(full text in `evidence/martin-pasquier/td-12_final_integration.txt`).

## Main difficulty

`src/analytics.py` contained the unit tests and imported `pytest` at module level:
the application worked on our machines but would fail with `ImportError` in a clean
environment. The tests were moved to `tests/` so that `requirements.txt` only lists
runtime dependencies.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png
