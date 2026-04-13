"""
Market data layer — wraps yfinance with Streamlit caching.
"""
import yfinance as yf
import pandas as pd
import streamlit as st

from config import QUOTE_CACHE_TTL, CHART_PERIOD_DEFAULT, CHART_INTERVAL_DEFAULT


@st.cache_data(ttl=QUOTE_CACHE_TTL)
def fetch_current_prices(tickers: tuple[str, ...]) -> dict[str, float]:
    """
    Return latest close price for each ticker.
    Uses tuple (not list) so it's hashable for st.cache_data.
    """
    if not tickers:
        return {}

    data = yf.download(
        list(tickers),
        period="2d",
        interval="1d",
        auto_adjust=True,
        progress=False,
    )

    prices: dict[str, float] = {}
    close = data["Close"] if len(tickers) > 1 else data[["Close"]]
    close.columns = [tickers[0]] if len(tickers) == 1 else list(close.columns)

    for ticker in tickers:
        series = close[ticker].dropna()
        prices[ticker] = float(series.iloc[-1]) if not series.empty else 0.0

    return prices


@st.cache_data(ttl=QUOTE_CACHE_TTL)
def fetch_ohlcv(
    ticker: str,
    period: str = CHART_PERIOD_DEFAULT,
    interval: str = CHART_INTERVAL_DEFAULT,
) -> pd.DataFrame:
    """
    Return OHLCV DataFrame for a single ticker.
    Columns: Open, High, Low, Close, Volume (DatetimeIndex).
    """
    df = yf.download(
        ticker,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False,
    )
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df


@st.cache_data(ttl=QUOTE_CACHE_TTL)
def fetch_news(ticker: str, max_items: int = 5) -> list[dict]:
    """
    Return recent news items for a ticker.
    Each item: {"title": str, "link": str, "publisher": str}
    """
    info = yf.Ticker(ticker).news or []
    return [
        {
            "title": item.get("content", {}).get("title", ""),
            "link": item.get("content", {}).get("canonicalUrl", {}).get("url", ""),
            "publisher": item.get("content", {}).get("provider", {}).get("displayName", ""),
        }
        for item in info[:max_items]
    ]
