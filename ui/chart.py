"""
Candlestick K-line chart using Plotly.
"""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from config import CHART_PERIOD_DEFAULT


_PERIOD_OPTIONS = {
    "1 个月": "1mo",
    "3 个月": "3mo",
    "6 个月": "6mo",
    "1 年": "1y",
    "2 年": "2y",
}


def render_chart(ticker: str, fetch_ohlcv_fn) -> None:
    """
    Render an interactive candlestick chart for `ticker`.
    `fetch_ohlcv_fn(ticker, period)` is injected to keep this UI component
    decoupled from the data layer (easier to test / swap).
    """
    col_title, col_period = st.columns([3, 1])
    with col_title:
        st.subheader(f"{ticker} K 线图")
    with col_period:
        period_label = st.selectbox(
            "周期",
            list(_PERIOD_OPTIONS.keys()),
            index=1,
            key=f"period_{ticker}",
            label_visibility="collapsed",
        )

    period = _PERIOD_OPTIONS[period_label]
    df: pd.DataFrame = fetch_ohlcv_fn(ticker, period)

    if df.empty:
        st.warning(f"无法获取 {ticker} 的历史数据。")
        return

    fig = go.Figure()

    fig.add_trace(
        go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name="OHLC",
            increasing_line_color="#ef5350",
            decreasing_line_color="#26a69a",
        )
    )

    # 20-day MA overlay
    ma20 = df["Close"].rolling(20).mean()
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=ma20,
            line={"color": "#ffa726", "width": 1.2},
            name="MA20",
        )
    )

    fig.update_layout(
        xaxis_rangeslider_visible=False,
        height=420,
        margin={"l": 0, "r": 0, "t": 8, "b": 0},
        legend={"orientation": "h", "y": 1.0},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis={"gridcolor": "#333", "showgrid": True},
        yaxis={"gridcolor": "#333", "showgrid": True, "side": "right"},
    )

    st.plotly_chart(fig, width="stretch")
