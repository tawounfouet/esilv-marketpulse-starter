
# MarketPulse — G06-T04

<p align="center">
  <img
    src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg"
    alt="ESILV"
    width="140"
  />
</p>

<p align="center">
  <strong>Multi-Source Financial Market Data Dashboard</strong>
</p>

<p align="center">
  ESILV — A4 — Python, Git and Linux
  <br>
  Academic year 2026–2027
</p>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-Version_Control-F05032?logo=git&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-Environment-FCC624?logo=linux&logoColor=black)
![Team](https://img.shields.io/badge/Team-G06--T04-blue)
![Status](https://img.shields.io/badge/Status-In_Development-orange)

---

## 1. Project overview

MarketPulse is a financial market data analysis project
developed by ESILV engineering students as part of the
Python, Git and Linux module.

The objective is to acquire, normalize and analyze market
data from different sources in order to compare the
performance of a financial instrument against a benchmark.

The project progressively integrates local CSV and JSON data,
Yahoo Finance, Bloomberg and an interactive Dash dashboard.

## 2. Financial objectives

MarketPulse aims to provide:

- Market data acquisition.
- Instrument and benchmark identification.
- Historical observation analysis.
- Date alignment and data normalization.
- Period return calculation.
- Base-100 comparison.
- Relative performance analysis.
- Financial data visualization.

The central financial question is:

> Is the selected financial instrument outperforming
> or underperforming its market benchmark?

## 3. Market configuration

| Parameter | Value |
|---|---|
| Instrument | AAPL — Apple Inc. |
| Benchmark | SP500 — S&P 500 |
| Lookback | 1 month |
| Interval | Daily |
| Currency | USD |

### Provider identifiers

| Provider | Instrument | Benchmark |
|---|---|---|
| Local CSV | AAPL | SP500 |
| Yahoo Finance | AAPL | ^GSPC |
| Bloomberg | AAPL US Equity | SPX Index |

## 4. Development team

| Student | GitHub |
|---|---|
| Charles Boullay | [@Tinmoiroine](https://github.com/Tinmoiroine) |
| Elsa Bouadjio | [@e1saaa](https://github.com/e1saaa) |
| Emin Boghos | [@eminboghos](https://github.com/eminboghos) |
| Lucas Hoareau Michel | [@lucashoareaumichel-eng](https://github.com/lucashoareaumichel-eng) |

Additional team information: [TEAM.md](TEAM.md).

## 5. Technologies

- Python
- Git and GitHub
- Linux and Bash
- GitHub Codespaces
- CSV and JSON
- Yahoo Finance via yfinance
- Bloomberg approved teaching samples
- Dash and Plotly — financial dashboard and visualization

## 6. Target architecture

```mermaid
flowchart TD
    A[Local CSV / JSON] --> D[Canonical Market Data]
    B[Yahoo Finance] --> D
    C[Bloomberg] --> D
    D --> E[Financial Analytics]
    E --> F[Market Snapshot]
    F --> G[Terminal Output]
    F --> H[Dash Dashboard]
```

The application is designed to separate data acquisition,
normalization, financial analytics and presentation.


## 7. Repository structure

```text
G06-T04/
├── config/
├── data/
│   └── sample/
├── docs/
├── evidence/
├── src/
│   ├── main.py
│   ├── analytics.py
│   ├── dashboard.py
│   └── providers/
│       ├── __init__.py
│       ├── yahoo_provider.py
│       └── bloomberg_provider.py
├── CONTRIBUTING.md
├── README.md
├── TEAM.md
├── TEAM_TEMPLATE.md
└── requirements.txt
```

### Application responsibilities

| File | Responsibility |
|---|---|
| main.py | Application orchestration and terminal output |
| analytics.py | Financial calculations and date alignment |
| dashboard.py | Dash presentation layer |
| yahoo_provider.py | Yahoo Finance data acquisition |
| bloomberg_provider.py | Bloomberg sample acquisition and normalization |

Both the terminal and the dashboard consume the shared
build_market_snapshot() function.


## 8. Installation

Clone the repository:

```bash
git clone https://github.com/eminboghos/G06-T04.git
cd G06-T04
```

Create a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the dependencies declared for the current stage:

```bash
python -m pip install -r requirements.txt
```


## 9. Running MarketPulse

### Final provider configuration

| Parameter | Value |
|---|---|
| Provider | Bloomberg stage |
| Access mode | APPROVED_SAMPLE |
| Instrument | AAPL — Apple Inc. |
| Benchmark | SP500 — S&P 500 |
| Lookback | 1 month |
| Interval | Daily |

The final execution path uses instructor-approved
Bloomberg teaching samples.

No Bloomberg account or live connection is required.

### Terminal execution

From the repository root:

```bash
python src/main.py
```

### Dashboard execution

```bash
python src/dashboard.py
```

The dashboard is available at:

http://localhost:8050

When using GitHub Codespaces, open port 8050 from
the Ports panel.

The dashboard displays:

- Instrument and benchmark information.
- Provider and access mode.
- Lookback and interval.
- Instrument return.
- Benchmark return.
- Relative performance.
- Base-100 comparison chart.

The dashboard and terminal use the same financial
snapshot, ensuring consistent analytical results.

APPROVED_SAMPLE data is illustrative teaching data
and does not demonstrate live Bloomberg connectivity.


## 10. Financial indicators

### Period return

The period return measures the percentage change between
the first and last closing prices.

```math
R = \left(\frac{P_T}{P_0}-1\right)\times100
```

### Base-100 normalization

Base-100 normalization allows financial assets with
different initial prices to be compared.

```math
B_t = \frac{P_t}{P_0}\times100
```

### Relative performance

Relative performance is calculated as the difference between
the instrument return and the benchmark return.

```math
R_{relative}=R_{instrument}-R_{benchmark}
```

Relative performance is expressed in percentage points.

## 11. Local sample data

The educational sample dataset contains 21 daily
observations for both AAPL and SP500.

| Indicator | AAPL | SP500 |
|---|---:|---:|
| First close | 250.00 | 6600.00 |
| Last close | 266.20 | 6742.00 |
| Period return | 6.48% | 2.15% |
| Initial base 100 | 100.00 | 100.00 |
| Final base 100 | 106.48 | 102.15 |

AAPL outperforms the benchmark by approximately
4.33 percentage points over this sample period.

These figures are calculated from illustrative teaching data
and are not certified historical market observations.


## 12. Project development status

| TD | Subject | Status |
|---|---|---|
| TD01 | Bootstrap and Linux | Environment established |
| TD02 | Python, CSV and JSON | Implemented |
| TD03 | Git Local Workflow | Individual commits available |
| TD04 | Branches and Merge | Branch workflow demonstrated |
| TD05 | Remote Branch and PR | Collaborative workflow established |
| TD06 | Code Review | Review workflow introduced |
| TD07 | Financial Analytics | Integrated |
| TD08 | Yahoo Finance | Provider available |
| TD09 | Bloomberg Introduction | Field mapping documented |
| TD10 | Bloomberg Provider | Integrated — APPROVED_SAMPLE |
| TD11 | Dash Dashboard | Integrated |
| TD12 | Integration and Release | Final validation |

### Final application scope

- Local educational market data.
- Yahoo Finance provider module.
- Bloomberg approved sample provider.
- Canonical market data normalization.
- Financial analytics.
- Shared application snapshot.
- Terminal presentation.
- Dash financial dashboard.

The selected final runtime uses Bloomberg APPROVED_SAMPLE.


## 13. Bloomberg access

Two teaching modes are defined:

- LIVE: authorized Bloomberg environment.
- APPROVED_SAMPLE: instructor-provided educational data.

The documented Bloomberg implementation currently uses
the approved sample mode.

APPROVED_SAMPLE does not demonstrate live Bloomberg connectivity.

See [Bloomberg Field Mapping](docs/BLOOMBERG_FIELD_MAPPING.md).

## 14. Git workflow

The team follows a collaborative Git workflow:

```mermaid
flowchart LR
    A[Feature branch] --> B[Development]
    B --> C[Commit]
    C --> D[Push]
    D --> E[Pull Request]
    E --> F[Code Review]
    F --> G[Merge into main]
```

See [CONTRIBUTING.md](CONTRIBUTING.md).

## 15. Individual contributions

Individual submissions, execution traces and screenshots
are stored in the `evidence/` directory.

- [Charles Boullay](evidence/boullaycharles/)
- [Elsa Bouadjio](evidence/elsa-bouadjio/)
- [Emin Boghos](evidence/eminboghos/)
- [Lucas Hoareau Michel](evidence/lucas-hoareau/)

Git history and Pull Requests provide additional
traceability of individual contributions.
Final assessment evidence:

- [Checkpoint C](evidence/checkpoint-c/)


## 16. Course documentation

- [Practical lab index](docs/labs/README.md)
- [Student onboarding](docs/01_STUDENT_ONBOARDING.md)
- [Checkpoint and evidence requirements](docs/04_CHECKPOINTS_AND_EVIDENCE.md)
- [Team working agreement](TEAM.md)
- [Contribution guidelines](CONTRIBUTING.md)

## 17. Security

The repository must never contain:

- Passwords.
- API keys.
- GitHub access tokens.
- SSH private keys.
- Bloomberg credentials.
- Confidential financial data.

## 18. Academic context

- School: ESILV — Ecole Supérieure d'Ingénieurs Léonard de Vinci
- Course: MESIFI472326 — Python, Git, Linux
- Level: A4
- Team: G06-T04
- Academic year: 2026–2027

MarketPulse is an educational financial engineering project.

---

**MarketPulse — ESILV — G06-T04**
