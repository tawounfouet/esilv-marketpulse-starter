
# Checkpoint C — Integration and Release

## Student

- Name: Charles Boullay
- GitHub: [@Tinmoiroine](https://github.com/Tinmoiroine)
- Team: G06-T04
- School: ESILV
- Academic year: 2026–2027

## Personal contributions

### TD10 — Bloomberg Provider

Integration of the Bloomberg approved sample provider
and the shared application snapshot.

- Branch: `feature/td10-integration`
- Commit: `8eca3a1`
- Pull Request: [#13](https://github.com/eminboghos/G06-T04/pull/13)

### TD11 — Dash Dashboard

Implementation of the financial dashboard using Dash
and Plotly.

- Branch: `feature/dash-dashboard`
- Commit: `d63dbdf`
- Evidence commit: `0fc52a6`
- Pull Request: [#15](https://github.com/eminboghos/G06-T04/pull/15)

### TD12 — Integration and Release

Finalization of the documentation, dependency verification
and reproducibility testing.

- Branch: `feature/final-integration`
- Commit: `31b1638`
- Pull Request: [#17](https://github.com/eminboghos/G06-T04/pull/17)
- Final release merge commit: `2d6c64d`

## Final provider

- Provider: Bloomberg stage
- Access mode: APPROVED_SAMPLE
- Instrument: AAPL — Apple Inc.
- Benchmark: SP500 — S&P 500
- Lookback: 1 month
- Interval: Daily

The application uses instructor-approved educational
sample data, not live Bloomberg market data.

## Financial results

| Indicator | Result |
|---|---:|
| AAPL period return | +6.48% |
| SP500 period return | +2.15% |
| Relative performance | +4.33 pts |
| AAPL final base 100 | 106.48 |
| SP500 final base 100 | 102.15 |

## Application architecture

The terminal and dashboard consume the same
`build_market_snapshot()` function.

Data acquisition and normalization are handled
by the provider modules.

Financial calculations are handled by `analytics.py`.

The dashboard is responsible only for presentation.

## Reproducibility

The final integrated application was tested
using a fresh repository clone and an isolated
Python virtual environment.

```bash
git clone https://github.com/eminboghos/G06-T04.git
cd G06-T04

python -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
python -m pip check

python src/main.py
python src/dashboard.py
```

The dashboard is available on port 8050.

## Main difficulty

Managing Git branches correctly during the TD11
integration.

A dashboard commit was initially created on the local
main branch. The commit was transferred to the dedicated
feature branch and main was restored to origin/main
without losing the work or rewriting remote history.

## Review and merge

The final integration Pull Request was merged.

Formal GitHub review evidence is not yet documented.

## Evidence

- [01_final_market_data.png](01_final_market_data.png)
- [02_dash_dashboard.png](02_dash_dashboard.png)
- [03_final_pull_request.png](03_final_pull_request.png)
- [04_reproducible_run.png](04_reproducible_run.png)

## Conclusion

The final MarketPulse application combines market
data acquisition, normalization, financial analytics,
terminal output and a Dash dashboard.

The release process demonstrates the importance of
documentation, reproducibility and collaborative
Git workflows.

---

Charles Boullay — @Tinmoiroine — G06-T04
