# Personal Trading Dashboard

基于 Python + Streamlit 构建的个人股票 AI 看板，集实时行情追踪、持仓盈亏分析与 AI 决策辅助于一体。

## 功能特性

- **资产概览** — 总市值、总成本、浮动盈亏、最佳持仓一览
- **K 线图** — Plotly 交互式蜡烛图，叠加 MA20，支持多时间周期切换
- **持仓明细** — 盈亏着色表格，实时显示每笔持仓收益率
- **AI 分析** — 接入 Qwen 大模型，自动抓取最新新闻并生成情绪评分与操作建议

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端框架 | Streamlit |
| 行情数据 | yfinance |
| 图表 | Plotly |
| 数据处理 | Pandas, NumPy |
| AI 引擎 | Qwen (DashScope OpenAI 兼容接口) |

## 项目结构

```
personal-trading-dashboard/
├── app.py                  # Streamlit 入口，编排所有模块
├── config.py               # 全局配置（路径、TTL、模型参数）
├── holdings.json           # 持仓数据，可直接编辑
├── .env                    # API Key（不提交到 git）
├── requirements.txt
├── data/
│   ├── portfolio.py        # 持仓加载器
│   └── market.py           # yfinance 行情封装（带缓存）
├── logic/
│   ├── pnl.py              # P&L 计算引擎（纯函数）
│   └── ai_analyzer.py      # Qwen AI 分析模块
└── ui/
    ├── overview.py         # 资产概览卡片
    ├── chart.py            # K 线图组件
    ├── holdings_table.py   # 持仓明细表
    └── ai_panel.py         # AI 建议面板
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置持仓

编辑 `holdings.json`，填入你的股票代码、持股数量和买入均价：

```json
{
  "portfolio": [
    {"ticker": "AAPL", "shares": 10, "cost": 175.5},
    {"ticker": "NVDA", "shares": 5,  "cost": 420.0}
  ]
}
```

### 3. 配置 AI Key（可选）

创建 `.env` 文件并填入 DashScope API Key：

```bash
echo "DASHSCOPE_API_KEY=your_key_here" > .env
```

未配置时 AI 面板显示占位数据，其余功能不受影响。

> 在 [DashScope 控制台](https://dashscope.console.aliyun.com/) 申请 API Key，并按需修改 `config.py` 中的 `QWEN_MODEL`。

### 4. 启动

```bash
streamlit run app.py
```

浏览器访问 http://localhost:8501
