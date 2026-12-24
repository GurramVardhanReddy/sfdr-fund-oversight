"""Write the oversight pack: a short markdown report an Investment Director can read."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def _table(df: pd.DataFrame, cols: list[str], limit: int | None = None) -> str:
    if df.empty:
        return "_None._\n"
    d = df[cols].head(limit) if limit else df[cols]
    head = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    body = "".join("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |\n"
                   for row in d.itertuples(index=False))
    return head + body


def write_pack(path: Path, stats: dict, summary: pd.DataFrame, exc: pd.DataFrame) -> None:
    sev = stats["exceptions"]
    lines = [
        f"# Responsible investment oversight pack: SPDR UCITS ETFs ({stats['day']})",
        "",
        ("Public data only: SPDR daily holdings, SPDR fact sheets (SFDR classification and index "
        "description) and Norges Bank Investment Management's exclusion list as an independent "
        "reference screen. Exceptions are prompts for review, not findings of breach: index providers "
        "use their own revenue thresholds and data."),
        "",
        "## Summary",
        f"- Funds in the holdings file: {stats['funds_in_holdings']}; fact sheets parsed: {stats['factsheets_parsed']}",
        f"- Holding lines: {stats['holding_lines']:,}",
        f"- SFDR classification (0 = not disclosed): {stats['sfdr_counts']}",
        f"- NBIM reference entries: {stats['nbim_entries']} ({stats['nbim_themes']})",
        f"- Holding lines matching an NBIM entry: {stats['matched_lines']}",
        f"- Exceptions: {sev}",
        f"- Load errors: {len(stats['load_errors'])}",
        "",
        "## HIGH: review first",
        _table(exc[exc["severity"] == "HIGH"] if not exc.empty else exc,
               ["fund_name", "sfdr_article", "check", "detail"]),
        "## MEDIUM",
        _table(exc[exc["severity"] == "MEDIUM"] if not exc.empty else exc,
               ["fund_name", "sfdr_article", "check", "detail"], limit=40),
        "## Funds by exception count",
        _table(summary.sort_values(["HIGH", "MEDIUM", "LOW"], ascending=False),
               ["fund_name", "sfdr_article", "stated_exclusions", "HIGH", "MEDIUM", "LOW"], limit=25),
    ]
    if stats["load_errors"]:
        lines += ["## Load errors", *[f"- {e}" for e in stats["load_errors"]]]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
