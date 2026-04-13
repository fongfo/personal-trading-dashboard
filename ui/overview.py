"""
Portfolio overview — summary metric cards.
"""
import streamlit as st

from logic.pnl import PortfolioSummary, PositionPnL


def render_overview(summary: PortfolioSummary, positions: list[PositionPnL]) -> None:
    pnl_color = "normal" if summary.total_pnl >= 0 else "inverse"

    cols = st.columns(4)
    with cols[0]:
        st.metric(
            label="总市值",
            value=f"${summary.total_value:,.2f}",
            delta=None,
        )
    with cols[1]:
        st.metric(
            label="总成本",
            value=f"${summary.total_cost:,.2f}",
        )
    with cols[2]:
        st.metric(
            label="浮动盈亏",
            value=f"${summary.total_pnl:,.2f}",
            delta=f"{summary.total_pnl_pct:+.2f}%",
            delta_color=pnl_color,
        )
    with cols[3]:
        best = max(positions, key=lambda p: p.pnl_pct)
        st.metric(
            label="最佳持仓",
            value=best.ticker,
            delta=f"{best.pnl_pct:+.2f}%",
            delta_color="normal" if best.pnl_pct >= 0 else "inverse",
        )
