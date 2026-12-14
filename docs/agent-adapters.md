# Agents

Three adapters ship in the repository root. Each one tells a specific coding agent
what this project is and how to call it.

| Agent | File | How it loads |
|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/skills/yyexe/SKILL.md` | read at session start; the skill is available as a slash command |
| Codex | `AGENTS.md` | read automatically when the repo is in the workspace |
| Gemini CLI | `GEMINI.md` | read from the workspace on start |
| Anything else | `SKILL.md` | generic skill description — name, triggers, commands, output contract |

## Why three files instead of one

Each agent reads a different filename. Keeping them separate means every agent gets
its native entry point without a symlink or a build step. The content differs only
in framing; the commands, the output contract and the rules are identical.

## What the agent is told

- Run `yyexe screen <strategy> --no-llm` for a deterministic screen — no API key.
- Report picks as data. No buy/sell call, no price target.
- `null` means the data source did not return the field. Do not fill it in.
- A strategy only runs on markets listed in its `market_scope`; check with
  `yyexe strategies` before passing `--market`.

## Adding a fourth adapter

Create the file the agent expects at the repository root, point it at `SKILL.md` for
the capability description, and keep the repo-specific notes (layout, conventions,
verification commands) in the adapter itself.
