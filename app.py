"""
Personal Trading Dashboard — Streamlit entry point.

Run:
    streamlit run app.py
"""
import streamlit as st

from config import PAGE_TITLE, PAGE_ICON
from data.portfolio import load_holdings
from data.market import fetch_current_prices, fetch_ohlcv, fetch_news
from logic.pnl import compute_positions, compute_portfolio_summary
from logic.ai_analyzer import analyze_ticker
from ui.overview import render_overview
from ui.chart import render_chart
from ui.holdings_table import render_holdings_table
from ui.ai_panel import render_ai_panel


# ── Page config ───────────────────────────────────────────────────────────── #
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ── Sidebar ───────────────────────────────────────────────────────────────── #
with st.sidebar:
    st.title("⚙️ 设置")
    auto_refresh = st.toggle("自动刷新 (60s)", value=False)
    if auto_refresh:
        st.rerun()  # triggers once; cache TTL handles de-duplication

    st.divider()
    st.caption("持仓数据来源: holdings.json")
    st.caption("行情数据来源: yfinance")


# ── Main ──────────────────────────────────────────────────────────────────── #
st.title(f"{PAGE_ICON} {PAGE_TITLE}")

# 1. Load holdings
try:
    holdings = load_holdings()
except Exception as exc:
    st.error(f"无法加载持仓文件: {exc}")
    st.stop()

tickers = tuple(h.ticker for h in holdings)

# 2. Fetch real-time prices (cached)
with st.spinner("正在获取行情数据…"):
    prices = fetch_current_prices(tickers)

# 3. Compute P&L
positions = compute_positions(holdings, prices)
summary = compute_portfolio_summary(positions)

# 4. Overview cards
render_overview(summary, positions)

st.divider()

# 5. Chart + AI panel (two-column layout)
col_chart, col_ai = st.columns([3, 2], gap="large")

with col_chart:
    selected_ticker = st.selectbox(
        "选择股票查看 K 线",
        tickers,
        key="chart_ticker",
    )
    render_chart(
        selected_ticker,
        fetch_ohlcv_fn=lambda ticker, period: fetch_ohlcv(ticker, period=period),
    )

with col_ai:
    with st.spinner("正在获取 AI 分析…"):
        analyses = [
            analyze_ticker(ticker, fetch_news(ticker))
            for ticker in tickers
        ]
    render_ai_panel(analyses)

st.divider()

# 6. Holdings table
render_holdings_table(positions)

# 7. Footer
st.caption("数据仅供参考，不构成投资建议。行情延迟约 1 分钟。")
