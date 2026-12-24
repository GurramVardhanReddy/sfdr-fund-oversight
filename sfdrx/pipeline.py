"""Run the oversight checks for one snapshot day and write the outputs.

    python -m sfdrx.pipeline data/raw/2026-12-24

Writes reports/<day>/exceptions.csv, fund_summary.csv, oversight_pack.md and keeps
every table in data/sfdrx.duckdb for ad-hoc SQL.
"""
from __future__ import annotations

import sys
from pathlib import Path

import duckdb
import pandas as pd

from sfdrx.holdings import load_spdr_zip
from sfdrx.report import write_pack
from sfdrx.sources import THEMES, esg_style_name, load_factsheets, norm_name, parse_nbim

SEVERITY_ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2, "INFO": 3}


def match_exclusions(holdings: pd.DataFrame, nbim: pd.DataFrame) -> pd.DataFrame:
    """Join equity holdings to NBIM entries on normalised company name (current or
    former name). Returns one row per holding line that matched."""
    eq = holdings[holdings["asset_class"] == "Equity"].copy()
    eq["name_key"] = eq["security_name"].map(norm_name)
    keys = []
    for _, r in nbim.iterrows():
        for nm, how in ((r["company"], "name"), (r["former_name"], "former name")):
            k = norm_name(nm)
            if k:
                keys.append({"name_key": k, "nbim_company": r["company"], "match_on": how,
                             "category": r["category"], "criterion": r["criterion"],
                             "decision": r["decision"], "theme": r["theme"]})
    keydf = pd.DataFrame(keys).drop_duplicates(["name_key", "nbim_company", "criterion"])
    return eq.merge(keydf, on="name_key", how="inner")


def fund_checks(funds: pd.DataFrame) -> list[dict]:
    out = []
    for _, f in funds.iterrows():
        art = None if pd.isna(f["sfdr_article"]) else int(f["sfdr_article"])
        base = {"fund_isin": f["fund_isin"], "fund_name": f["fund_name"], "sfdr_article": art}
        if not f["factsheet"]:
            out.append({**base, "check": "factsheet_unavailable", "severity": "INFO",
                        "detail": "No fact sheet could be downloaded or read; SFDR status unknown."})
            continue
        if art is None:
            out.append({**base, "check": "sfdr_not_disclosed", "severity": "INFO",
                        "detail": "Fact sheet gives no SFDR classification (treated as Article 6 / not promoted)."})
        if f["esg_name"] and (art is None or art == 6):
            out.append({**base, "check": "esg_name_without_art8", "severity": "HIGH",
                        "detail": "Fund name uses an ESG-style term but the fund is not classified Article 8 or 9."})
        if art in (8, 9) and not f["stated_exclusions"]:
            out.append({**base, "check": "art8_exclusions_not_specified", "severity": "MEDIUM",
                        "detail": ("Article 8 fund whose fact sheet describes its screens only in general terms "
                                   "(e.g. 'controversial business activities' or 'ESG criteria'), so the specific "
                                   "exclusions cannot be checked from it; obtain the index methodology or the "
                                   "SFDR pre-contractual annex.")})
    return out


def holding_checks(matches: pd.DataFrame, funds: pd.DataFrame) -> list[dict]:
    meta = funds.set_index("fund_isin")
    out = []
    for _, m in matches.iterrows():
        if m["fund_isin"] not in meta.index:
            continue
        f = meta.loc[m["fund_isin"]]
        art = None if pd.isna(f["sfdr_article"]) else int(f["sfdr_article"])
        stated = set(filter(None, (f["stated_exclusions"] or "").split(",")))
        promoted = art in (8, 9)
        if m["theme"] and m["theme"] in stated:
            if m["theme"] == "ungc_conduct":
                # Conduct screens are judgements: NBIM's Council on Ethics and the index
                # provider's UN Global Compact assessment can disagree in good faith.
                sev, check = ("MEDIUM" if promoted else "LOW"), "conduct_screen_disagreement"
                detail = (f"Fund screens on UN Global Compact principles; holds {m['security_name']} "
                          f"({m['weight_pct']:.3f}%), which NBIM excludes for: {m['criterion']}. "
                          f"Ask the index provider for its current assessment of this company.")
            else:
                sev, check = ("HIGH" if promoted else "MEDIUM"), "holds_company_in_stated_exclusion"
                detail = (f"Fund says it excludes {m['theme'].replace('_', ' ')}; holds {m['security_name']} "
                          f"({m['weight_pct']:.3f}%), on NBIM's list for: {m['criterion']}. Check the index "
                          f"provider's own screen (revenue thresholds differ) before escalating.")
        elif promoted:
            sev, check = "LOW", "art8_holds_nbim_listed_company"
            detail = (f"Holds {m['security_name']} ({m['weight_pct']:.3f}%), on NBIM's list for: "
                      f"{m['criterion']}. Not a theme the fund says it excludes; note for the RI review.")
        else:
            continue
        out.append({"fund_isin": m["fund_isin"], "fund_name": f["fund_name"], "sfdr_article": art,
                    "check": check, "severity": sev, "detail": detail,
                    "holding": m["security_name"], "holding_isin": m["isin"],
                    "weight_pct": m["weight_pct"], "nbim_company": m["nbim_company"],
                    "nbim_decision": m["decision"], "match_on": m["match_on"]})
    return out


def run(raw_day: str | Path, out_root: str | Path = "reports", db: str | Path = "data/sfdrx.duckdb") -> dict:
    raw = Path(raw_day)
    day = raw.name
    holdings, hold_errs = load_spdr_zip(raw / "spdr_ie_all.zip")
    funds, fs_errs = load_factsheets(raw / "factsheets")
    # Fact sheet code == the holdings file name ('holdings-daily-emea-en-<code>.xlsx').
    ids = (holdings.assign(code=holdings["source_file"].str.removeprefix("holdings-daily-emea-en-")
                           .str.removesuffix(".xlsx"))
           .groupby("code")[["fund_isin", "fund_name"]].first().reset_index())
    funds = ids.merge(funds, on="code", how="left")
    funds["esg_name"] = funds["fund_name"].map(esg_style_name)
    funds["factsheet"] = funds["sfdr_article"].notna() | funds["index_description"].notna()
    funds["stated_exclusions"] = funds["stated_exclusions"].fillna("")
    funds["sfdr_article"] = funds["sfdr_article"].astype("Int64")
    nbim = parse_nbim((raw / "nbim_exclusions.html").read_text(encoding="utf-8", errors="replace"))
    matches = match_exclusions(holdings, nbim)

    rows = fund_checks(funds) + holding_checks(matches, funds)
    exc = pd.DataFrame(rows)
    if not exc.empty:
        exc["sfdr_article"] = exc["sfdr_article"].astype("Int64")
        exc["sev_rank"] = exc["severity"].map(SEVERITY_ORDER)
        exc = exc.sort_values(["sev_rank", "fund_name", "check"]).drop(columns="sev_rank")

    held = holdings.groupby("fund_isin").agg(as_of=("as_of", "max"), lines=("security_name", "size"))
    summary = funds.merge(held, on="fund_isin", how="left")
    counts = exc.groupby(["fund_isin", "severity"]).size().unstack(fill_value=0) if not exc.empty else pd.DataFrame()
    summary = summary.merge(counts, left_on="fund_isin", right_index=True, how="left")
    for s in SEVERITY_ORDER:
        if s not in summary:
            summary[s] = 0
    summary[list(SEVERITY_ORDER)] = summary[list(SEVERITY_ORDER)].fillna(0).astype(int)

    out = Path(out_root) / day
    out.mkdir(parents=True, exist_ok=True)
    exc.to_csv(out / "exceptions.csv", index=False)
    summary.drop(columns=["index_description"]).to_csv(out / "fund_summary.csv", index=False)

    Path(db).parent.mkdir(parents=True, exist_ok=True)
    with duckdb.connect(str(db)) as con:
        for name, df in {"holdings": holdings, "funds": funds, "nbim": nbim,
                         "matches": matches, "exceptions": exc, "fund_summary": summary}.items():
            con.register("df", df)
            con.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM df")
            con.unregister("df")

    stats = {
        "day": day,
        "funds_in_holdings": int(holdings["fund_isin"].nunique()),
        "holding_lines": len(holdings),
        "factsheets_parsed": int(funds["factsheet"].sum()),
        "sfdr_counts": funds.loc[funds["factsheet"], "sfdr_article"].fillna(0).astype(int).value_counts().sort_index().to_dict(),
        "nbim_entries": len(nbim),
        "nbim_themes": nbim["theme"].fillna("other").value_counts().to_dict(),
        "matched_lines": len(matches),
        "exceptions": exc["severity"].value_counts().to_dict() if not exc.empty else {},
        "load_errors": hold_errs + fs_errs,
        "themes_tested": list(THEMES),
    }
    write_pack(out / "oversight_pack.md", stats, summary, exc)
    return stats


if __name__ == "__main__":
    s = run(sys.argv[1])
    for k, v in s.items():
        print(f"{k}: {v}")
