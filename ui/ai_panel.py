"""
AI analysis panel — displays Gemini-generated insights per ticker.
"""
import streamlit as st

from logic.ai_analyzer import AIAnalysis


_RECOMMENDATION_COLORS = {
    "Buy": "#26a69a",
    "Hold": "#ffa726",
    "Sell": "#ef5350",
}

_SENTIMENT_EMOJI = {
    "Bullish": "📈",
    "Neutral": "➡️",
    "Bearish": "📉",
}


def render_ai_panel(analyses: list[AIAnalysis]) -> None:
    st.subheader("AI 市场分析")

    if not analyses:
        st.info("暂无分析结果。")
        return

    stub_warning_shown = False

    for analysis in analyses:
        if analysis.is_stub and not stub_warning_shown:
            st.warning(
                "⚠️ Gemini API 未配置，当前显示占位数据。"
                "请设置 `GEMINI_API_KEY` 环境变量以启用真实 AI 分析。",
                icon="🔑",
            )
            stub_warning_shown = True

        with st.expander(
            f"{analysis.ticker}  |  "
            f"{_SENTIMENT_EMOJI.get(analysis.sentiment_label, '')} {analysis.sentiment_label}  |  "
            f"建议: **{analysis.recommendation}**",
            expanded=False,
        ):
            rec_color = _RECOMMENDATION_COLORS.get(analysis.recommendation, "#888")

            cols = st.columns([1, 3])
            with cols[0]:
                st.markdown(
                    f"""
                    <div style='text-align:center; padding: 16px;
                                border-radius: 8px; background:{rec_color}22;
                                border: 1px solid {rec_color}'>
                        <div style='font-size:2rem'>{_SENTIMENT_EMOJI.get(analysis.sentiment_label,'')}</div>
                        <div style='font-size:1.2rem; font-weight:bold; color:{rec_color}'>
                            {analysis.recommendation}
                        </div>
                        <div style='font-size:0.85rem; color:#aaa'>
                            情绪得分: {analysis.sentiment_score:+.2f}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with cols[1]:
                st.markdown("**新闻摘要**")
                st.write(analysis.summary)
                st.markdown("**分析理由**")
                st.write(analysis.reasoning)
