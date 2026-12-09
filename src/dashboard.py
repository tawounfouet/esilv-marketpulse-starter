from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dash import Dash, html, dcc, Input, Output
import plotly.graph_objects as go
from src.main import build_market_snapshot


THEMES = {
    "dark": {
        "background": "#111827",
        "card": "#1e293b",
        "text": "#ffffff",
        "border": "#475569",
        "instrument": "#38bdf8",
        "benchmark": "#fb7185",
        "template": "plotly_dark"
    },
    "light": {
        "background": "#f1f5f9",
        "card": "#ffffff",
        "text": "#111827",
        "border": "#cbd5e1",
        "instrument": "#0284c7",
        "benchmark": "#e11d48",
        "template": "plotly_white"
    }
}


def create_base_100_figure(s, theme="dark", show_benchmark=True):
    colors = THEMES[theme]
    fig = go.Figure()

    for key in ["instrument", "benchmark"]:
        if key == "benchmark" and not show_benchmark:
            continue

        rows = s[key + "_base_100"]

        fig.add_scatter(
            x=[r["date"] for r in rows],
            y=[r["value"] for r in rows],
            name=s[key]["ticker"],
            mode="lines",
            line={"color": colors[key], "width": 2}
        )

    fig.add_hline(y=100, line_dash="dot")

    fig.update_layout(
        title="Base-100 comparison",
        xaxis_title="Date",
        yaxis_title="Base 100",
        template=colors["template"],
        paper_bgcolor=colors["card"],
        plot_bgcolor=colors["card"],
        font_color=colors["text"],
        hovermode="x unified"
    )

    return fig


def render_header(s, theme):
    return html.Div([
        html.H1("MarketPulse"),
        html.H3(
            f"{s['instrument']['name']} vs "
            f"{s['benchmark']['name']}"
        ),
        html.P(
            f"{s['provider']} | "
            f"{s['lookback']} | {s['interval']}"
        )
    ])


def render_kpis(s, theme):
    colors = THEMES[theme]
    dates = s["common_dates"]

    def card(label, value, details=""):
        return html.Div([
            html.Div(label),
            html.H2(value),
            html.Small(details)
        ], style={
            "backgroundColor": colors["card"],
            "border": f"1px solid {colors['border']}",
            "borderRadius": "10px",
            "padding": "18px",
            "flex": "1 1 200px"
        })

    return html.Div([
        card(
            s["instrument"]["ticker"],
            f"{s['instrument_return']:+.2f}%"
        ),
        card(
            s["benchmark"]["ticker"],
            f"{s['benchmark_return']:+.2f}%"
        ),
        card(
            "Relative performance",
            f"{s['relative_performance']:+.2f} pp"
        ),
        card(
            "Common observations",
            str(len(dates)),
            f"{dates[0]} to {dates[-1]}"
        )
    ], style={
        "display": "flex",
        "flexWrap": "wrap",
        "gap": "12px",
        "marginBottom": "20px"
    })


def page_style(theme):
    return {
        "backgroundColor": THEMES[theme]["background"],
        "color": THEMES[theme]["text"],
        "fontFamily": "Arial, sans-serif",
        "minHeight": "100vh",
        "padding": "24px"
    }


def button_style(theme):
    return {
        "backgroundColor": THEMES[theme]["card"],
        "color": THEMES[theme]["text"],
        "border": f"1px solid {THEMES[theme]['border']}",
        "borderRadius": "6px",
        "padding": "10px 16px",
        "cursor": "pointer"
    }


def create_app(snapshot=None):
    if snapshot is None:
        snapshot = build_market_snapshot()

    app = Dash(__name__)

    app.layout = html.Div([
        html.Div(
            render_header(snapshot, "dark"),
            id="header-container"
        ),

        html.Button(
            "Light Mode",
            id="theme-toggle-btn",
            n_clicks=0,
            style=button_style("dark")
        ),

        dcc.Checklist(
            id="visible-series",
            options=[
                {"label": " Benchmark", "value": "benchmark"}
            ],
            value=["benchmark"],
            style={"margin": "16px 0"}
        ),

        html.Div(
            render_kpis(snapshot, "dark"),
            id="kpi-container"
        ),

        dcc.Graph(
            id="market-chart",
            figure=create_base_100_figure(snapshot)
        )

    ], id="page", style=page_style("dark"))

    @app.callback(
        Output("page", "style"),
        Output("header-container", "children"),
        Output("kpi-container", "children"),
        Output("market-chart", "figure"),
        Output("theme-toggle-btn", "children"),
        Output("theme-toggle-btn", "style"),
        Input("theme-toggle-btn", "n_clicks"),
        Input("visible-series", "value")
    )
    def update_dashboard(n_clicks, selected_values):
        theme = "light" if (n_clicks or 0) % 2 else "dark"
        show = "benchmark" in (selected_values or [])

        return (
            page_style(theme),
            render_header(snapshot, theme),
            render_kpis(snapshot, theme),
            create_base_100_figure(snapshot, theme, show),
            "Dark Mode" if theme == "light" else "Light Mode",
            button_style(theme)
        )

    return app


def main():
    app = create_app()
    app.run(debug=False)


if __name__ == "__main__":
    main()
