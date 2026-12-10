
from dash import Dash, dcc, html
import plotly.graph_objects as go

from main import build_market_snapshot


# ==================================================
# 1. Application and shared market snapshot
# ==================================================

app = Dash(__name__)
app.title = "MarketPulse - G06-T04"

snapshot = build_market_snapshot()

provider = snapshot["provider"]
access_mode = snapshot.get("access_mode")

lookback = snapshot["lookback"]
interval = snapshot["interval"]

instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]

instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]

instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]

provider_label = provider

if access_mode:
    provider_label = f"{provider} - {access_mode}"


# ==================================================
# 2. Dashboard styles
# ==================================================

BACKGROUND = "#0f172a"
CARD_BACKGROUND = "#1e293b"
TEXT_COLOR = "#f8fafc"
SECONDARY_TEXT = "#94a3b8"
POSITIVE_COLOR = "#4ade80"
NEGATIVE_COLOR = "#f87171"

CARD_STYLE = {
    "backgroundColor": CARD_BACKGROUND,
    "padding": "20px",
    "borderRadius": "12px",
    "border": "1px solid #334155",
    "flex": "1",
    "minWidth": "180px"
}


# ==================================================
# 3. Display helpers
# ==================================================

def context_item(label, value):

    return html.Div(
        [
            html.P(
                label,
                style={
                    "color": SECONDARY_TEXT,
                    "marginBottom": "5px"
                }
            ),

            html.H3(
                value,
                style={"marginTop": "0"}
            )
        ],
        style=CARD_STYLE
    )


def performance_card(label, value, unit):

    color = (
        POSITIVE_COLOR
        if value >= 0
        else NEGATIVE_COLOR
    )

    return html.Div(
        [
            html.P(
                label,
                style={"color": SECONDARY_TEXT}
            ),

            html.H2(
                f"{value:+.2f}{unit}",
                style={
                    "color": color,
                    "fontSize": "32px",
                    "margin": "0"
                }
            )
        ],
        style=CARD_STYLE
    )


# ==================================================
# 4. Market configuration
# ==================================================

context = html.Div(
    [
        context_item(
            "Instrument",
            f"{instrument['ticker']} - {instrument['name']}"
        ),

        context_item(
            "Benchmark",
            f"{benchmark['ticker']} - {benchmark['name']}"
        ),

        context_item("Lookback", lookback),

        context_item("Interval", interval)
    ],
    style={
        "display": "flex",
        "gap": "15px",
        "flexWrap": "wrap",
        "marginBottom": "20px"
    }
)


# ==================================================
# 5. Performance indicators
# ==================================================

performance = html.Div(
    [
        performance_card(
            "Instrument Return",
            instrument_return,
            "%"
        ),

        performance_card(
            "Benchmark Return",
            benchmark_return,
            "%"
        ),

        performance_card(
            "Relative Performance",
            relative_performance,
            " pts"
        )
    ],
    style={
        "display": "flex",
        "gap": "15px",
        "flexWrap": "wrap",
        "marginBottom": "25px"
    }
)


# ==================================================
# 6. Base-100 comparison chart
# ==================================================

figure = go.Figure()

figure.add_trace(
    go.Scatter(
        x=[
            row["date"]
            for row in instrument_base_100
        ],

        y=[
            row["value"]
            for row in instrument_base_100
        ],

        mode="lines",
        name=instrument["ticker"],

        line={
            "color": "#60a5fa",
            "width": 3
        }
    )
)

figure.add_trace(
    go.Scatter(
        x=[
            row["date"]
            for row in benchmark_base_100
        ],

        y=[
            row["value"]
            for row in benchmark_base_100
        ],

        mode="lines",
        name=benchmark["ticker"],

        line={
            "color": "#fbbf24",
            "width": 3
        }
    )
)

figure.update_layout(

    title="Instrument vs Benchmark - Base 100",

    xaxis_title="Date",
    yaxis_title="Base 100",

    template="plotly_dark",

    paper_bgcolor=CARD_BACKGROUND,
    plot_bgcolor=CARD_BACKGROUND,

    font={"color": TEXT_COLOR},

    hovermode="x unified",

    height=470,

    legend={
        "orientation": "h",
        "y": -0.2
    },

    margin={
        "l": 60,
        "r": 30,
        "t": 70,
        "b": 70
    }
)


# ==================================================
# 7. Final dashboard layout
# ==================================================

app.layout = html.Div(
    [
        html.H1(
            "MarketPulse",
            style={
                "fontSize": "38px",
                "marginBottom": "5px"
            }
        ),

        html.P(
            "Multi-Source Financial Market Data Dashboard",
            style={
                "color": SECONDARY_TEXT,
                "fontSize": "17px"
            }
        ),

        html.P(
            "ESILV - G06-T04",
            style={"color": SECONDARY_TEXT}
        ),

        html.Hr(
            style={"borderColor": "#334155"}
        ),

        html.P(
            f"Provider: {provider_label}",
            style={
                "color": "#93c5fd",
                "fontWeight": "bold",
                "marginBottom": "25px"
            }
        ),

        context,

        performance,

        html.Div(
            dcc.Graph(
                id="base-100-chart",
                figure=figure
            ),
            style={
                "backgroundColor": CARD_BACKGROUND,
                "borderRadius": "12px",
                "padding": "12px"
            }
        ),

        html.P(
            "Illustrative teaching data - Not live Bloomberg data."
            if access_mode == "APPROVED_SAMPLE"
            else f"Data source: {provider_label}",

            style={
                "color": SECONDARY_TEXT,
                "textAlign": "center",
                "marginTop": "25px"
            }
        )
    ],

    style={
        "backgroundColor": BACKGROUND,
        "color": TEXT_COLOR,
        "fontFamily": "Arial, sans-serif",
        "minHeight": "100vh",
        "padding": "35px"
    }
)


# ==================================================
# 8. Run Dash
# ==================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8050,
        debug=False
    )
