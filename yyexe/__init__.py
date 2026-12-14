# -*- coding: utf-8 -*-
"""yyexe — 自动选股 Skill"""

__version__ = "0.5.0"

from yyexe.pipeline import screen
from yyexe.evaluate import evaluate_saved_run, evaluate_saved_runs
from yyexe.daily_brief import (
    build_cross_strategy_synthesis,
    generate_ai_daily_brief,
    resolve_strategy_display_names,
)
from yyexe.daily_report import (
    build_daily_report,
    load_daily_report_runs,
    render_daily_im_card,
)
from yyexe.daily_report_html import render_daily_report_html, write_daily_report_html
from yyexe.doctor import doctor_radar_readiness
from yyexe.market_digest import (
    build_markets_digest,
    load_multi_market_runs,
    render_market_digest_im_card,
)
from yyexe.market_regime import compute_market_regime, compute_market_regime_series
from yyexe.mcp import MCPServer, serve_mcp
from yyexe.notify import push_daily_report
from yyexe.pattern_replay import load_cn_benchmark, render_replay_markdown, replay_patterns
from yyexe.patterns import list_patterns, scan_patterns
from yyexe.performance_history import build_strategy_performance_summary
from yyexe.diagnose import diagnose_stock, render_diagnosis_markdown
from yyexe.strategy import (
    apply_strategy_overrides,
    compare_strategies,
    list_strategies,
    strategy_facets,
    strategy_to_yaml,
)
from yyexe.audit import audit_project
from yyexe.overview import build_overview
from yyexe.run_history import build_strategy_run_summary
from yyexe.server import build_api_response, serve_api
from yyexe.source_history import build_data_source_history
from yyexe.strategy_cards import build_strategy_cards
from yyexe.strategy_templates import get_strategy_template, list_strategy_templates

__all__ = [
    "__version__",
    "screen",
    "evaluate_saved_run",
    "evaluate_saved_runs",
    "build_cross_strategy_synthesis",
    "build_daily_report",
    "generate_ai_daily_brief",
    "load_daily_report_runs",
    "render_daily_im_card",
    "render_daily_report_html",
    "resolve_strategy_display_names",
    "write_daily_report_html",
    "build_markets_digest",
    "load_multi_market_runs",
    "render_market_digest_im_card",
    "doctor_radar_readiness",
    "compute_market_regime",
    "compute_market_regime_series",
    "push_daily_report",
    "list_patterns",
    "scan_patterns",
    "load_cn_benchmark",
    "render_replay_markdown",
    "replay_patterns",
    "build_strategy_performance_summary",
    "apply_strategy_overrides",
    "diagnose_stock",
    "list_strategies",
    "compare_strategies",
    "render_diagnosis_markdown",
    "strategy_facets",
    "strategy_to_yaml",
    "get_strategy_template",
    "list_strategy_templates",
    "audit_project",
    "build_overview",
    "build_strategy_run_summary",
    "build_data_source_history",
    "build_strategy_cards",
    "build_api_response",
    "serve_api",
    "MCPServer",
    "serve_mcp",
]
