# MCP

`yyexe mcp` exposes the screener as a Model Context Protocol server over STDIO.
Any MCP client — Claude Code, Codex, Gemini CLI, or your own — can call it.

## Start

```bash
yyexe mcp
```

No install beyond the package itself. `uvx yyexe mcp` works too if you use `uv`.

## Client configuration

Claude Code — `~/.claude.json` or project `.mcp.json`:

```json
{
  "mcpServers": {
    "yyexe": { "command": "yyexe", "args": ["mcp"] }
  }
}
```

Gemini CLI — `.gemini/settings.json`:

```json
{
  "mcpServers": {
    "yyexe": { "command": "yyexe", "args": ["mcp"] }
  }
}
```

Codex — `~/.codex/config.toml`:

```toml
[mcp_servers.yyexe]
command = "yyexe"
args = ["mcp"]
```

## What the tools do

The server wraps the same engine the CLI uses: list strategies, run a screen on a
given market, read a saved run, evaluate it. Tool output is the same JSON shape as
`yyexe screen`.

## Notes

- STDIO only. There is no HTTP listener and no port to open.
- The server inherits the caller's environment, so `LLM_*` and API keys set in the
  client's environment reach it unchanged.
- `--no-llm` behaviour is available per call; without an API key the tools fall back
  to rule scoring rather than failing.
