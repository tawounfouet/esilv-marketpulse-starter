"""TD12 - Cohérence entre le snapshot (CLI) et le dashboard Dash."""

import sys
from math import isclose
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from src.dashboard import create_base_100_figure  # noqa: E402
from src.main import build_market_snapshot  # noqa: E402

TOL = 1e-9

# 1. Un seul snapshot, en mode autorisé, réutilisé pour tous les contrôles
snapshot = build_market_snapshot(provider_mode="APPROVED_SAMPLE")
assert "APPROVED_SAMPLE" in snapshot["provider"]

instrument = snapshot["instrument_base_100"]
benchmark = snapshot["benchmark_base_100"]
assert len(instrument) > 0, "Aucune date commune entre instrument et benchmark"

# 2. Les deux séries base 100 ont exactement les mêmes dates
instrument_dates = [row["date"] for row in instrument]
benchmark_dates = [row["date"] for row in benchmark]
assert instrument_dates == benchmark_dates

# 3. Le premier point de chaque série vaut 100
assert isclose(instrument[0]["value"], 100.0, abs_tol=TOL)
assert isclose(benchmark[0]["value"], 100.0, abs_tol=TOL)

# 4. Rendement instrument - rendement benchmark = performance relative
assert isclose(
    snapshot["instrument_return"] - snapshot["benchmark_return"],
    snapshot["relative_performance"],
    abs_tol=TOL,
)

# Le dernier point base 100 correspond au rendement de la période
assert isclose(instrument[-1]["value"] - 100.0, snapshot["instrument_return"], abs_tol=1e-6)
assert isclose(benchmark[-1]["value"] - 100.0, snapshot["benchmark_return"], abs_tol=1e-6)

# 5. Les traces de la figure correspondent aux séries du snapshot
fig = create_base_100_figure(snapshot, is_dark=True)
assert len(fig.data) == 2

for trace, series in zip(fig.data, (instrument, benchmark)):
    assert list(trace.x) == [row["date"] for row in series]
    assert len(trace.y) == len(series)
    assert all(isclose(y, row["value"], abs_tol=TOL) for y, row in zip(trace.y, series))

print("Tous les tests TD12 de cohérence CLI / Dash ont réussi.")
