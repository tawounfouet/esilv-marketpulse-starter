# Checkpoint C

Status: COMPLETE

## Student

- Name: Wiliams Lopes
- GitHub: @Wilivms

## Contribution

- Branch: `feature/bloomberg-provider`
- Main commits:
  - 32ad2a0 feat(bloomberg): implement approved sample provider
  - ed7ecc9 test(bloomberg): add TD10 validation script
- Pull Request: #7

## Work completed

Implemented `src/providers/bloomberg_provider.py` in `APPROVED_SAMPLE` mode: mapping of
the Bloomberg fields to the canonical rows, 21 valid observations for AAPL and SP500,
rejection of empty lists, missing `close_value` and duplicated dates. LIVE mode is not
simulated.

Provider mode used: `APPROVED_SAMPLE` (authorized teaching fallback, not LIVE Bloomberg).

Results: AAPL +6.48 %, SP500 +2.15 %, relative performance +4.33 pts.

## Main difficulty

Keeping APPROVED_SAMPLE clearly distinct from LIVE so the output never claims live
Bloomberg data.

## Evidence

- 01_final_market_data.png : `python src/main.py`, mode `Bloomberg stage - APPROVED_SAMPLE`
- 02_dash_dashboard.png : `python src/dashboard.py`, KPI cards and base 100 chart
- 03_final_pull_request.png : PR #7 `feature/bloomberg-provider` -> `main`, merged
- 04_reproducible_run.png : fresh `git clone`, venv, `pip install -r requirements.txt`, checks, `python src/main.py`
