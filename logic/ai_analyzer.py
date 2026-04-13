"""
AI analysis module — Qwen (DashScope) integration via OpenAI-compatible API.

INTEGRATION GUIDE
-----------------
1. Install:  pip install openai
2. Set env:  export DASHSCOPE_API_KEY="your_key_here"
3. Verify the model name in DashScope console and update QWEN_MODEL in config.py.
   Common options: qwen-turbo, qwen-plus, qwen-max, qwen3-235b-a22b

The public interface (analyze_ticker) is stable — swap the stub for the real
implementation without touching any caller.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

from config import DASHSCOPE_API_KEY, DASHSCOPE_BASE_URL, QWEN_MODEL


@dataclass
class AIAnalysis:
    ticker: str
    sentiment_score: float        # -1.0 (bearish) … +1.0 (bullish)
    sentiment_label: str          # "Bullish" | "Neutral" | "Bearish"
    summary: str                  # 2-3 sentence news digest
    recommendation: str           # "Buy" | "Hold" | "Sell"
    reasoning: str                # Brief rationale
    is_stub: bool = False


def analyze_ticker(ticker: str, news_items: list[dict]) -> AIAnalysis:
    """
    Run AI analysis for a single ticker given its recent news.
    Falls back to a labelled stub when DASHSCOPE_API_KEY is not set.
    """
    if not DASHSCOPE_API_KEY:
        return _stub_analysis(ticker)

    try:
        return _call_qwen(ticker, news_items)
    except Exception as exc:
        return AIAnalysis(
            ticker=ticker,
            sentiment_score=0.0,
            sentiment_label="Neutral",
            summary=f"AI 分析请求失败: {exc}",
            recommendation="Hold",
            reasoning="API 调用出错，默认持仓。",
            is_stub=True,
        )


def _call_qwen(ticker: str, news_items: list[dict]) -> AIAnalysis:
    from openai import OpenAI  # lazy import — only required when API key is set

    client = OpenAI(api_key=DASHSCOPE_API_KEY, base_url=DASHSCOPE_BASE_URL)

    news_text = "\n".join(
        f"- {item['title']} ({item['publisher']})" for item in news_items
    ) or "（暂无最新新闻）"

    prompt = f"""你是一名专业的股票分析师。请根据以下 {ticker} 的最新新闻进行分析。

新闻列表：
{news_text}

请仅返回如下 JSON 格式（不要包含任何其他文字）：
{{
  "sentiment_score": <-1.0 到 1.0 之间的浮点数>,
  "sentiment_label": "<Bullish|Neutral|Bearish>",
  "summary": "<2-3 句话的新闻摘要，中文>",
  "recommendation": "<Buy|Hold|Sell>",
  "reasoning": "<1-2 句话的分析理由，中文>"
}}"""

    response = client.chat.completions.create(
        model=QWEN_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    raw = response.choices[0].message.content or ""
    # Strip markdown code fences if present
    raw = re.sub(r"```(?:json)?", "", raw).strip()
    json_match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not json_match:
        raise ValueError(f"无法从响应中解析 JSON: {raw[:200]}")

    data = json.loads(json_match.group())
    return AIAnalysis(ticker=ticker, is_stub=False, **data)


def _stub_analysis(ticker: str) -> AIAnalysis:
    return AIAnalysis(
        ticker=ticker,
        sentiment_score=0.0,
        sentiment_label="Neutral",
        summary=(
            f"{ticker} 的 AI 分析暂不可用。"
            "请设置 DASHSCOPE_API_KEY 环境变量以启用 Qwen 实时分析。"
        ),
        recommendation="Hold",
        reasoning="未配置 API Key，默认持仓。",
        is_stub=True,
    )
