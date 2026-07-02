"""
Shared Plotly theme for WorkForceAI.

Call `apply_theme()` once near the top of any page (after importing
plotly) to make every px./go. chart on that page automatically match
the app's dark, brass-accented design system -- no need to touch
individual chart calls.
"""

import plotly.io as pio
import plotly.graph_objects as go

# Design tokens (mirrors assets/style.css)
BG = "#12161E"
GRID = "rgba(255,255,255,0.08)"
TEXT = "#EDEEF2"
TEXT_MUTED = "#9CA3B5"
FONT = "Inter, -apple-system, sans-serif"

COLORWAY = [
    "#C6A15B",  # brass (primary accent)
    "#6C93B8",  # steel blue
    "#49B389",  # muted green
    "#E3A94A",  # amber
    "#8C7FB8",  # soft violet
    "#E5626A",  # muted red
    "#5FB8C9",  # teal
    "#B8955F",  # warm tan
]

RISK_COLORS = {
    "safe": "#49B389",
    "watchlist": "#E3A94A",
    "at risk": "#E3A94A",
    "critical": "#E5626A",
}


def apply_theme():
    """Register and activate the WorkForceAI plotly template."""

    template = go.layout.Template()

    template.layout = go.Layout(
        colorway=COLORWAY,
        font=dict(family=FONT, color=TEXT_MUTED, size=13),
        title=dict(font=dict(family=FONT, color=TEXT, size=17)),
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        legend=dict(
            font=dict(color=TEXT_MUTED, size=12),
            bgcolor="rgba(0,0,0,0)",
        ),
        margin=dict(l=40, r=30, t=50, b=40),
        xaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID,
            linecolor=GRID,
            tickfont=dict(color=TEXT_MUTED),
            title=dict(font=dict(color=TEXT_MUTED)),
        ),
        yaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID,
            linecolor=GRID,
            tickfont=dict(color=TEXT_MUTED),
            title=dict(font=dict(color=TEXT_MUTED)),
        ),
        hoverlabel=dict(
            bgcolor="#1C2230",
            font=dict(color=TEXT, family=FONT),
            bordercolor=GRID,
        ),
    )

    pio.templates["workforceai"] = template
    pio.templates.default = "workforceai"


def style_fig(fig, height=None):
    """Apply transparent paper background + consistent height to a figure
    (useful for gauges/indicators that don't fully inherit axis theming)."""
    fig.update_layout(
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(family=FONT, color=TEXT_MUTED),
    )
    if height:
        fig.update_layout(height=height)
    return fig
