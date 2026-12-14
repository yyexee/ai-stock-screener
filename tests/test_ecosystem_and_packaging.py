from pathlib import Path
import json
import subprocess
import sys
import yaml

import yyexe


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def test_docker_and_compose_hardening() -> None:
    root = _repo_root()
    dockerfile = (root / "Dockerfile").read_text(encoding="utf-8")
    assert "USER yyexe" in dockerfile
    assert "HEALTHCHECK" in dockerfile
    assert "8765" in dockerfile
    assert "API_KEY" not in dockerfile and "SECRET" not in dockerfile

    dockerignore_lines = [ln.strip() for ln in (root / ".dockerignore").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.strip().startswith("#")]
    assert dockerignore_lines[0] == "*"
    assert "!/yyexe" in dockerignore_lines
    assert "!/pyproject.toml" in dockerignore_lines
    assert "!.env" not in dockerignore_lines
    assert "!/.env" not in dockerignore_lines

    compose = yaml.safe_load((root / "docker-compose.yml").read_text(encoding="utf-8"))
    svc = compose["services"]["yyexe"]
    assert "127.0.0.1:8765:8765" in svc["ports"]
    assert "yyexe_data:/app/data" in svc["volumes"]
    assert "yyexe_data" in compose["volumes"]


def test_community_health_citation_and_ecosystem_docs() -> None:
    root = _repo_root()
    cff = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
    assert str(cff["version"]) == yyexe.__version__
    assert cff["license"] == "Apache-2.0"
    assert cff["repository-code"] == "https://__UPSTREAM_REPO__"

    for rel in (
        "CONTRIBUTING.md",
        "SECURITY.md",
        ".github/ISSUE_TEMPLATE/bug_report.md",
        ".github/ISSUE_TEMPLATE/strategy_proposal.md",
        ".github/PULL_REQUEST_TEMPLATE.md",
        "docs/ecosystem.md",
    ):
        assert (root / rel).is_file(), f"Missing {rel}"

    eco = (root / "docs" / "ecosystem.md").read_text(encoding="utf-8")
    assert "ZhuLinsen/daily_stock_analysis" in eco
    assert "ZhuLinsen/alphaevo" in eco
    assert "yyexe mcp" in eco


def test_root_and_package_strategy_yamls_are_byte_identical() -> None:
    root = _repo_root()
    root_yamls = {p.name: p.read_bytes() for p in sorted((root / "strategies").glob("*.yaml"))}
    pkg_yamls = {p.name: p.read_bytes() for p in sorted((root / "yyexe" / "strategies").glob("*.yaml"))}
    assert root_yamls and root_yamls.keys() == pkg_yamls.keys()
    for name, payload in root_yamls.items():
        assert payload == pkg_yamls[name], f"YAML parity mismatch in {name}"


def test_skill_mirror_publish_workflow_and_benchmark_smoke() -> None:
    root = _repo_root()
    assert (root / "SKILL.md").read_bytes() == (root / ".github" / "skills" / "yyexe" / "SKILL.md").read_bytes()

    pub = yaml.safe_load((root / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8"))
    trigger = pub[True] if True in pub else pub["on"]
    assert "workflow_dispatch" in trigger
    assert "push" not in trigger
    assert pub["permissions"] == {"contents": "read"}
    assert pub["jobs"]["publish"]["permissions"]["id-token"] == "write"
    assert pub["jobs"]["publish"]["needs"] == "build"

    proc = subprocess.run(
        [sys.executable, str(root / "scripts" / "benchmark_smoke.py"), "--rows", "120", "--json"],
        cwd=str(root),
        text=True,
        capture_output=True,
        timeout=30,
        check=True,
    )
    payload = json.loads(proc.stdout)
    timings = payload["timings_ms"]
    for key in (
        "doctor_no_live_ms",
        "apply_hard_filters_ms",
        "hard_filter_waterfall_ms",
        "compute_screen_scores_ms",
        "summarize_portfolio_exposure_ms",
        "daily_cache_miss_ms",
        "daily_cache_hit_ms",
    ):
        assert timings[key] >= 0.0
    assert payload["cache_checks"]["hit_source"] == "tencent"
    assert payload["cache_checks"]["hit_stale"] is False
    assert payload["cache_checks"]["stale_cache_flagged"] is True


def test_top_level_public_api_exports_and_import_order() -> None:
    import importlib

    all_exports = yyexe.__all__
    assert len(all_exports) == len(set(all_exports))
    assert len(all_exports) == 43
    for sym in all_exports:
        assert getattr(yyexe, sym, None) is not None, f"Missing or None export: {sym}"

    expected_origin = {
        "build_cross_strategy_synthesis": "yyexe.daily_brief",
        "resolve_strategy_display_names": "yyexe.daily_brief",
        "load_daily_report_runs": "yyexe.daily_report",
        "render_daily_im_card": "yyexe.daily_report",
        "write_daily_report_html": "yyexe.daily_report_html",
        "build_markets_digest": "yyexe.market_digest",
        "load_multi_market_runs": "yyexe.market_digest",
        "render_market_digest_im_card": "yyexe.market_digest",
        "MCPServer": "yyexe.mcp",
        "serve_mcp": "yyexe.mcp",
        "load_cn_benchmark": "yyexe.pattern_replay",
        "render_replay_markdown": "yyexe.pattern_replay",
        "replay_patterns": "yyexe.pattern_replay",
        "diagnose_stock": "yyexe.diagnose",
        "render_diagnosis_markdown": "yyexe.diagnose",
        "apply_strategy_overrides": "yyexe.strategy",
        "strategy_to_yaml": "yyexe.strategy",
    }
    for sym, mod_name in expected_origin.items():
        assert sym in all_exports
        mod = importlib.import_module(mod_name)
        assert getattr(yyexe, sym) is getattr(mod, sym)

    root = _repo_root()
    for code in (
        "import yyexe; assert yyexe.MCPServer is not None",
        "import yyexe.mcp; import yyexe; assert yyexe.MCPServer is yyexe.mcp.MCPServer",
    ):
        proc = subprocess.run(
            [sys.executable, "-c", code],
            cwd=str(root),
            text=True,
            capture_output=True,
            timeout=20,
            check=False,
        )
        assert proc.returncode == 0, proc.stderr


def test_server_json_and_readme_zh_cn_quickstart_contract():
    import json

    root = _repo_root()
    server_path = root / "server.json"
    data = json.loads(server_path.read_text(encoding="utf-8"))
    assert data["name"] == "io.github.__UPSTREAM_REPO__"
    assert 1 <= len(data["description"]) <= 100
    assert data["version"] == yyexe.__version__
    assert data["packages"][0]["registryType"] == "pypi"
    assert data["packages"][0]["identifier"] == "yyexe"
    assert data["packages"][0]["transport"]["type"] == "stdio"

    zh_stub = (root / "README.zh-CN.md").read_text(encoding="utf-8")
    assert "yyexe run " not in zh_stub
    assert "yyexe quickstart" in zh_stub
    assert "<!-- mcp-name: io.github.__UPSTREAM_REPO__ -->" in (root / "README.md").read_text(
        encoding="utf-8"
    )


def test_benchmark_smoke_guards_bool_and_nonfinite_rows():
    from scripts.benchmark_smoke import run_benchmark

    res = run_benchmark(rows=True)  # type: ignore[arg-type]
    assert res["rows"] == 5000
    res_nan = run_benchmark(rows=float("nan"))  # type: ignore[arg-type]
    assert res_nan["rows"] == 5000
    res_small = run_benchmark(rows=10)
    assert res_small["rows"] == 50

