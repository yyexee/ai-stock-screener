<div align="center">

<a href="https://yyexe.pages.dev/">
  <img src="docs/assets/banner.svg" alt="yyexe — AI stock screener" width="520">
</a>

<a href="https://yyexe.pages.dev/">⬆️ 点击进入分析测试系统</a>



# yyexe

**AI stock screener for US equities** — factor strategies in YAML, 2,500+ ticker
snapshot, sector-diversified picks, structured JSON out. Runs as a CLI, an MCP
server, or an agent skill.

[![GitHub stars](https://img.shields.io/github/stars/yyexee/ai-stock-screener?style=social)](https://github.com/yyexee/ai-stock-screener/stargazers)
[![PyPI](https://img.shields.io/pypi/v/yyexe?color=2563eb)](https://pypi.org/project/yyexe/)
[![MCP](https://img.shields.io/badge/MCP-STDIO%20Ready-8b5cf6)](docs/mcp.md)
[![Agents](https://img.shields.io/badge/agents-Claude%20Code%20%7C%20Codex%20%7C%20Gemini-111827)](docs/agent-adapters.md)
[![Deps](https://img.shields.io/badge/core%20deps-4-0f766e)](pyproject.toml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3b82f6)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-10b981)](LICENSE)

[**快速开始**](#-30-秒跑通) · [**策略列表**](#-内置策略) · [**输出格式**](#-输出长什么样) · [**Agent 接入**](docs/agent-adapters.md) · [**MCP**](docs/mcp.md)

</div>

> [!TIP]
> **只装 4 个依赖。** `pip install ai-stock-screener` 装完就能跑美股筛选，不需要任何数据供应商账号。
> A 股数据源（akshare / baostock / tushare / efinance）被移到可选组，需要时 `pip install ai-stock-screener[cn]`。

---

## ⚡ 30 秒跑通

```bash
pip install ai-stock-screener
yyexe screen us_momentum_quality --no-llm --max-output 10
```

输出是一段 JSON，直接可以被 agent 或你自己的脚本消费：

```json
{
  "strategy": "us_momentum_quality",
  "market": "us",
  "snapshot_count": 2502,
  "after_filter_count": 1727,
  "picks": [
    { "rank": 1, "code": "DAL", "name": "Delta Air Lines, Inc.",
      "final_score": 78.31, "pe_ratio": 16.74, "industry": "Industrials" }
  ]
}
```

不需要 API key。加 `--no-llm` 就是纯规则打分，确定性、可复现。

## 🧩 内置策略

```bash
yyexe strategies
```

每个策略是一个 YAML 文件，`market_scope` 决定它能跑在哪些市场。改策略就是改 YAML，
不用碰 Python。当前美股可用的策略见 [`strategies/`](strategies/) —— 以 `us_momentum_quality`
为起点，其余按 `market_scope: [us]` 逐步补齐。

## 🤖 Agent 接入

三套适配层已经就位，装完直接用：

| Agent | 读哪个文件 | 怎么触发 |
|---|---|---|
| **Claude Code** | `CLAUDE.md` + `.claude/skills/yyexe/SKILL.md` | 说「筛几只美股」 |
| **Codex** | `AGENTS.md` | 同上 |
| **Gemini CLI** | `GEMINI.md` | 同上 |
| 其它 agent | `SKILL.md` | 通用 skill 描述 |

MCP 模式：

```bash
yyexe mcp        # STDIO，供任何 MCP 客户端接入
```

## 📐 输出长什么样

`screen` 固定返回这几个字段：`strategy` / `market` / `snapshot_count` /
`after_filter_count` / `picks[]`。`picks[]` 里每条含 `rank`、`code`、`name`、
`final_score`、`price`、`change_pct`、`pe_ratio`、`pb_ratio`、`industry`。

数据源没返回的字段是 `null`，不会被补造。

## 📄 许可与来源

Apache-2.0。本项目改编自 [AlphaSift](https://github.com/ZhuLinsen/alphasift)，
修改内容见 [`NOTICE`](NOTICE)。

> 本项目输出的是筛选结果，不构成投资建议。
