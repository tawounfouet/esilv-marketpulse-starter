# Checkpoint C - Roman Cianci

GitHub: @RomanCianci

Status: COMPLETE

## Contributions

I implemented the shared market snapshot, integrated the CLI,
completed the interactive Dash dashboard and added validation tests.

Pull requests:

- PR #16: Market snapshot and CLI integration
- PR #18: Interactive dashboard and validation

## Provider

Bloomberg APPROVED_SAMPLE was used for the final execution.
The LIVE Python hook is not implemented.

## Validation

All analytics, provider, snapshot and dashboard tests passed.

The dashboard was tested with both themes and benchmark
visibility settings.

## Reproducibility

The final repository was cloned into a new directory.
A fresh Python virtual environment was created and the
dependencies were installed successfully.

Both the CLI and dashboard were executed.

Validated commit: 87c37f250d4fecde53346a90b553c612b82777dc

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png

## Post-release validation

All tests were successfully executed again after the final
TD12 release was merged into main (commit d0f5b8a).
