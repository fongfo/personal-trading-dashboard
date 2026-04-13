"""
Holdings detail table with colour-coded P&L.
"""
import pandas as pd
import streamlit as st

from logic.pnl import PositionPnL


def _pnl_color(val: float) -> str:
    color = "#ef5350" if val < 0 else "#26a69a"
    return f"color: {color}; font-weight: bold"


def render_holdings_table(positions: list[PositionPnL]) -> None:
    st.subheader("持仓明细")

    rows = [
        {
            "股票代码": p.ticker,
            "持股数量": p.shares,
            "买入均价": p.cost_per_share,
            "现价": p.current_price,
            "市值": p.market_value,
            "浮盈/浮亏 ($)": p.unrealized_pnl,
            "收益率 (%)": p.pnl_pct,
        }
        for p in positions
    ]

    df = pd.DataFrame(rows)

    styled = (
        df.style
        .format(
            {
                "买入均价": "${:.2f}",
                "现价": "${:.2f}",
                "市值": "${:,.2f}",
                "浮盈/浮亏 ($)": "${:+,.2f}",
                "收益率 (%)": "{:+.2f}%",
            }
        )
        .map(_pnl_color, subset=["浮盈/浮亏 ($)", "收益率 (%)"])
        .set_properties(**{"text-align": "right"})
        .set_table_styles(
            [{"selector": "th", "props": [("text-align", "center")]}]
        )
    )

    st.dataframe(styled, width="stretch", hide_index=True)
