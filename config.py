"""
Application configuration and constants.
"""
import os
from pathlib import Path

from dotenv import load_dotenv
load_dotenv()

# --- Paths ---
ROOT_DIR = Path(__file__).parent
HOLDINGS_FILE = ROOT_DIR / "holdings.json"

# --- Qwen API (DashScope OpenAI-compatible endpoint) ---
# Set via environment variable: export DASHSCOPE_API_KEY="your_key_here"
DASHSCOPE_API_KEY: str | None = os.getenv("DASHSCOPE_API_KEY")
DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
QWEN_MODEL = "qwen3-235b-a22b"  # replace with exact model name from DashScope console

# --- Market Data ---
# Number of trading days for historical chart
CHART_PERIOD_DEFAULT = "3mo"
CHART_INTERVAL_DEFAULT = "1d"

# yfinance cache TTL (seconds) — avoids hammering the API on reruns
QUOTE_CACHE_TTL = 60

# --- UI ---
PAGE_TITLE = "Personal Trading Dashboard"
PAGE_ICON = "📈"
THEME_PRIMARY = "#00b4d8"
