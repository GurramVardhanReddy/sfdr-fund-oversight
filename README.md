# SFDR fund oversight: responsible-investment checks on UCITS ETFs

An oversight pipeline in the style of an investment oversight team's responsible-investment
review. For every Irish-domiciled SPDR UCITS ETF it reads the fund's **SFDR classification**
(Article 6 / 8 / 9) and the **exclusions its index says it applies**, then tests the fund's
**actual holdings** against an independent public reference screen, the exclusion list of
Norway's sovereign wealth fund (Norges Bank Investment Management, NBIM). The output is a
ranked exception list and a short oversight pack for review.

Public data only. Exceptions are **prompts for review, not findings of breach**: index
providers use their own data and revenue thresholds, and a company on NBIM's list can
legitimately pass another provider's screen.

## Inputs (all public)

| Source | What it gives | How |
|---|---|---|
| SPDR daily all-holdings zip | Holdings of 183 Irish SPDR UCITS ETFs (three file layouts) | `sfdrx/fetch.py` |
| SPDR fact sheet PDF, one per fund | SFDR classification, index description (the stated exclusions) | parsed with `pypdf` |
| NBIM exclusion list | 201 companies excluded or under observation, with the criterion | parsed from the HTML table |

The holdings loader is reused from my
[fund-holdings-exceptions](https://github.com/GurramVardhanReddy/fund-holdings-exceptions) project.

## Checks

| Check | Severity | Logic |
|---|---|---|
| `holds_company_in_stated_exclusion` | HIGH (Art 8/9) / MEDIUM (Art 6) | The fund's index description says it excludes a theme (thermal coal, controversial weapons, tobacco) and the fund holds a company NBIM excludes for that same theme |
| `conduct_screen_disagreement` | MEDIUM | The fund screens on UN Global Compact principles and holds a company NBIM excludes on conduct grounds (corruption, environmental damage, rights violations). Conduct screens are judgements, so this asks for the provider's assessment rather than flagging a breach |
| `art8_exclusions_not_specified` | MEDIUM | An Article 8 fund whose fact sheet describes its screens only generically ("controversial business activities", "ESG criteria"), so the exclusions cannot be verified from it; the methodology or the SFDR pre-contractual annex is needed |
| `esg_name_without_art8` | HIGH | The fund name uses an ESG-style term (ESG, Climate, Paris, Screened, Leaders, SRI...) but the fund is not Article 8 or 9 |
| `art8_holds_nbim_listed_company` | LOW | An Article 8 fund holds an NBIM-listed company for a theme the fund does not claim to exclude: a note for the RI review |
| `sfdr_not_disclosed`, `factsheet_unavailable` | INFO | Coverage gaps |

Holdings are matched to NBIM names (current and former) after normalising legal suffixes
(`Corp/The`, `Co. Ltd. Class H`, `COMMON STOCK`...). Words that change identity (`Group`,
`Holdings`, `New`) are kept: an early version matched Vector Ltd (a New Zealand utility) to
Vector Group (a US tobacco company), and a test now guards against it.

## Results (holdings as of 23 Dec 2026, run 24 Dec 2026)

- **183** funds, **171,324** holding lines, **178** fact sheets read (5 not published), 0 load errors.
- SFDR: **23** funds are Article 8, none Article 9; 155 fact sheets give no SFDR classification.
- **1,241** holding lines in **72** funds matched **137** distinct NBIM-listed companies.
- Exceptions: **4 HIGH, 22 MEDIUM, 18 LOW**, 160 INFO.
  - **HIGH (3 Article 8 funds):** funds that state a thermal coal or controversial weapons
    exclusion but hold NRG Energy, Xcel Energy, SDIC Power (coal) or Jacobs Solutions
    (nuclear weapons), between 0.016% and 0.105% of the fund each.
  - **MEDIUM:** 12 conduct-screen disagreements in 3 funds (e.g. Barrick Mining, Toronto-Dominion
    Bank, Caterpillar), and **10 of the 23 Article 8 funds** describe their exclusions only in
    general terms on the fact sheet.
  - No fund uses an ESG-style name without an Article 8 classification.

The full pack is in [`reports/2026-12-24/oversight_pack.md`](reports/2026-12-24/oversight_pack.md),
with `exceptions.csv` and `fund_summary.csv` alongside it.

## Run

```bash
pip install -r requirements.txt
bash scripts/run.sh            # fetch today's files, then run the checks
# or, for a day already on disk:
python -m sfdrx.pipeline data/raw/2026-12-24
```

Every table (holdings, funds, NBIM list, matches, exceptions) is kept in `data/sfdrx.duckdb`
for SQL follow-up. CI (GitHub Actions) runs `ruff` and the `pytest` suite on every push.

## Limits

- Fact sheets describe exclusions in prose; specific thresholds (e.g. 5% vs 30% coal revenue)
  live in index methodologies and SFDR annexes, which this version does not read.
- Name matching is exact after normalisation, so it can miss companies listed under a very
  different name; ISIN-level matching would need a licensed reference dataset.
- NBIM's list is one investor's policy, used here as an independent reference, not a standard
  the funds have committed to.
- One snapshot day so far; no history of category changes yet.
