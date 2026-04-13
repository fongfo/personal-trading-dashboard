# 个人股票 AI Dashboard 开发设计文档

## 1. 项目概述
本项目旨在为个人投资者打造一个集实时行情追踪、个人仓位盈亏分析以及 AI 驱动的市场决策辅助于一体的综合看板。

## 2. 核心技术栈
- **编程语言**: Python 3.10+
- **前端框架**: Streamlit
- **数据源**: `yfinance` (股票实时行情与历史数据)
- **AI 引擎**: Google Gemini API (用于新闻摘要、情绪分析及操作建议)
- **数据处理**: Pandas, NumPy

## 3. 系统架构设计

### 3.1 数据层 (Data Layer)
- **仓位管理**: 支持从 `holdings.json` 加载用户持仓数据（代码、股数、买入成本）。
- **实时行情**: 通过 `yfinance` 获取最新成交价。

### 3.2 逻辑层 (Logic Layer)
- **P&L 计算引擎**: 实时计算单笔持仓及总组合的浮盈/浮亏、收益率。
- **AI 分析模块**: 提取股票新闻，调用 Gemini API 生成情绪分和操作建议。

### 3.3 展示层 (Presentation Layer)
- **Dashboard 布局**: 资产概览卡片、实时 K 线图、持仓明细表及 AI 建议面板。

## 4. 配置文件结构 (holdings.json)
```json
{
  "portfolio": [
    {"ticker": "AAPL", "shares": 10, "cost": 175.5},
    {"ticker": "NVDA", "shares": 5, "cost": 420.0}
  ]
}

