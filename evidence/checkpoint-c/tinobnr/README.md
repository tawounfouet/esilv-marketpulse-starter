# Checkpoint C - Tino Bonnier

GitHub: @tinobnr

Status: COMPLETE

## Contribution

- PR #14: test(bloomberg): cover provider modes and unknown ticker
  (branch test/bloomberg-provider-modes, commit c497a36, reviewed and merged)
- Post-merge code review of PR #11 (Bloomberg provider)

## Provider

Bloomberg APPROVED_SAMPLE was used for the final execution.
The LIVE Python hook is not implemented: mode="LIVE" raises
NotImplementedError, which is checked by the tests of PR #14.

## Validation

- python -m tests.test_analytics
- python -m tests.test_bloomberg_provider
- python -m tests.test_bloomberg_modes
- python -m unittest tests.test_market_snapshot tests.test_dashboard

All tests passed.

## Reproducibility

The final repository was cloned with GitHub Desktop into a new folder,
a fresh virtual environment was created, the dependencies were installed,
then python src/main.py and python src/dashboard.py were executed.

Validated commit: <commit noté avec git log --oneline -1>

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png