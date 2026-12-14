# Usage

## Install

```bash
pip install ai-stock-screener
```

Four dependencies: `pandas`, `pyyaml`, `requests`, `yfinance`. No data vendor account.

A-shares are behind an optional extra:

```bash
pip install ai-stock-screener[cn]
```

## Screen

```bash
yyexe screen us_momentum_quality --no-llm --max-output 10
```

| flag | meaning |
|---|---|
| `--market` | `us` (default), `hk`, `jp`, `kr`, `tw`, `in`, or `cn` |
| `--no-llm` | pure rule scoring — deterministic, no API key |
| `--max-output` | how many picks to return |
| `--output FILE` | also write the JSON to a file |
| `--save-run` | keep the run so `evaluate` can score it later |

`--market` is optional. Without it the screener runs on US equities.

## List what is available

```bash
yyexe strategies     # strategies, with market tags
yyexe markets        # market metadata and trading sessions
```

## Evaluate after the fact

```bash
yyexe evaluate --market us      # score saved runs against the latest snapshot
yyexe performance               # aggregate by strategy
```

## Output shape

```json
{
  "strategy": "us_momentum_quality",
  "market": "us",
  "snapshot_count": 2502,
  "after_filter_count": 1727,
  "picks": [
    {
      "rank": 1, "code": "DAL", "name": "Delta Air Lines, Inc.",
      "final_score": 78.36, "price": 85.58, "change_pct": 6.76,
      "pe_ratio": 16.74, "pb_ratio": 2.49, "industry": "Industrials"
    }
  ]
}
```

Fields the data source did not return are `null`. They are never filled in with a guess.

## Troubleshooting

```bash
yyexe doctor          # environment, data sources, configuration
yyexe check           # quick sanity check
```

If `yfinance` is missing, `screen --market us` fails with
`All snapshot sources failed for market us`. Install it: `pip install yfinance`.
