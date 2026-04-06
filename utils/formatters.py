from __future__ import annotations
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def style_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Return a lightly formatted copy of the DataFrame (numeric rounding)."""
    styled = df.copy()
    for col in styled.select_dtypes(include="float").columns:
        styled[col] = styled[col].round(2)
    return styled


def bar_chart(df: pd.DataFrame, x: str, y: str, title: str = "", color: str | None = None):
    fig = px.bar(df, x=x, y=y, title=title, color=color,
                 color_discrete_sequence=px.colors.qualitative.Bold)
    fig.update_layout(
        plot_bgcolor  = "rgba(0,0,0,0)",
        paper_bgcolor = "rgba(0,0,0,0)",
        font_color    = "#FAFAFA",
    )
    return fig


def pie_chart(df: pd.DataFrame, names: str, values: str, title: str = ""):
    fig = px.pie(df, names=names, values=values, title=title,
                 color_discrete_sequence=px.colors.qualitative.Bold)
    fig.update_layout(
        paper_bgcolor = "rgba(0,0,0,0)",
        font_color    = "#FAFAFA",
    )
    return fig


def line_chart(df: pd.DataFrame, x: str, y: str | list[str], title: str = ""):
    fig = px.line(df, x=x, y=y, title=title, markers=True,
                  color_discrete_sequence=px.colors.qualitative.Bold)
    fig.update_layout(
        plot_bgcolor  = "rgba(0,0,0,0)",
        paper_bgcolor = "rgba(0,0,0,0)",
        font_color    = "#FAFAFA",
    )
    return fig


def kpi_card(label: str, value: str, delta: str = "") -> dict:
    return {"label": label, "value": value, "delta": delta}
