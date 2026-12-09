from dash import Dash, html, dcc
import plotly.graph_objects as go
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.main import build_market_snapshot

s = build_market_snapshot()

fig = go.Figure()

for key in ["instrument", "benchmark"]:
    rows = s[key + "_base_100"]

    fig.add_scatter(
        x=[r["date"] for r in rows],
        y=[r["value"] for r in rows],
        name=s[key]["ticker"]
    )

fig.update_layout(
    title="Base-100 comparison",
    xaxis_title="Date",
    yaxis_title="Base 100"
)

app = Dash(__name__)

app.layout = html.Div([
    html.H1("MarketPulse"),

    html.H2("Market information"),
    html.P(f"Instrument: {s['instrument']['name']}"),
    html.P(f"Benchmark: {s['benchmark']['name']}"),
    html.P(f"Provider: {s['provider']}"),
    html.P(f"Lookback: {s['lookback']}"),
    html.P(f"Interval: {s['interval']}"),

    html.H2("Performance comparison"),
    html.P(f"Instrument return: {s['instrument_return']:.2f}%"),
    html.P(f"Benchmark return: {s['benchmark_return']:.2f}%"),
    html.P(f"Relative performance: {s['relative_performance']:.2f} pp"),

    dcc.Graph(figure=fig)
])

if __name__ == "__main__":
    app.run(debug=False)
