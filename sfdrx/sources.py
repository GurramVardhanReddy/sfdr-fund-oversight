"""Parse the two reference sources: SPDR fact sheets and the NBIM exclusion list."""
from __future__ import annotations

import html
import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

# Exclusion themes we can test against the NBIM list. Each theme maps the words a
# fund uses in its index description to the NBIM criteria that mean the same thing.
THEMES = {
    "thermal_coal": {
        "fund_words": r"thermal coal|\bcoal\b",
        "nbim_criteria": r"coal",
    },
    "controversial_weapons": {
        "fund_words": r"controversial weapons|cluster munitions|anti-personnel|nuclear weapons",
        "nbim_criteria": r"nuclear weapons|cluster munitions|anti-personnel|weapons that through normal use",
    },
    "tobacco": {
        "fund_words": r"tobacco",
        "nbim_criteria": r"tobacco",
    },
    "ungc_conduct": {
        "fund_words": r"global compact|ungc",
        "nbim_criteria": r"human rights|corruption|environmental damage|violations|conflict|carbon",
    },
}

_SFDR_RE = re.compile(r"SFDR Fund Classification\s*SFDR\s*-\s*Article\s*(\d)", re.IGNORECASE)


def pdf_text(path: str | Path) -> str:
    reader = PdfReader(str(path))
    return "\n".join((p.extract_text() or "") for p in reader.pages)


def parse_factsheet(text: str, code: str) -> dict:
    """Pull the SFDR classification and the index description out of one fact
    sheet. Fund name and ISIN come from the holdings file, which is cleaner."""
    sfdr = _SFDR_RE.search(text)
    desc = ""
    m = re.search(r"(?:Index Description|Investment Strategy)\s*(.+?)(?:\n(?:Tax Status|Fund Information|Key Facts)\b)",
                  text, re.DOTALL)
    if m:
        desc = " ".join(m.group(1).split())
    themes = sorted(t for t, spec in THEMES.items() if re.search(spec["fund_words"], desc, re.IGNORECASE))
    return {
        "code": code,
        "sfdr_article": int(sfdr.group(1)) if sfdr else None,
        "index_description": desc or None,
        "stated_exclusions": ",".join(themes),
    }


def esg_style_name(name: str | None) -> bool:
    return bool(re.search(r"\b(ESG|Paris|Climate|Sustainable|Screened|Leaders|SRI|Transition|Green)\b",
                          name or "", re.IGNORECASE))


def load_factsheets(folder: str | Path) -> tuple[pd.DataFrame, list[str]]:
    rows, errors = [], []
    for pdf in sorted(Path(folder).glob("*.pdf")):
        try:
            rows.append(parse_factsheet(pdf_text(pdf), pdf.stem))
        except Exception as exc:  # noqa: BLE001  one unreadable PDF must not stop the run
            errors.append(f"{pdf.name}: {exc}")
    return pd.DataFrame(rows), errors


def _cell_text(cell: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", cell)).replace("\xa0", " ").split())


def parse_nbim(page: str) -> pd.DataFrame:
    """NBIM's table: company (with 'Former ...' names), category, criterion,
    decision (Exclusion | Observation), publishing date."""
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.DOTALL | re.IGNORECASE):
        cells = [_cell_text(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.DOTALL | re.IGNORECASE)]
        if len(cells) < 5 or cells[0].lower().startswith("company"):
            continue
        company, former, category, criterion, decision = cells[:5]
        date = cells[5] if len(cells) > 5 else None
        rows.append({
            "company": company,
            "former_name": former.removeprefix("Former ").strip() or None,
            "category": category,
            "criterion": criterion,
            "decision": decision,
            "published": date,
        })
    df = pd.DataFrame(rows)
    if not df.empty:
        df["theme"] = df["criterion"].map(_theme_for)
    return df


def _theme_for(criterion: str) -> str | None:
    for theme, spec in THEMES.items():
        if re.search(spec["nbim_criteria"], criterion or "", re.IGNORECASE):
            return theme
    return None


_SUFFIXES = re.compile(
    r"\b(inc|incorporated|corp|corporation|co|company|ltd|limited|plc|sa|se|ag|nv|bv|spa|ab|asa|"
    r"oyj|as|bhd|berhad|tbk|pt|pjsc|ojsc|jsc|the|class [a-z]|cl [a-z]|adr|reg|ord|"
    r"shs|common|stock)\b"
)


def norm_name(name: str | None) -> str:
    """Normalise a company name so 'AES Corp/The' and 'AES CORP' compare equal."""
    if not isinstance(name, str) or not name.strip():
        return ""
    s = name.lower().replace("&", " and ")
    s = re.sub(r"[/().,'\-]", " ", s)
    s = _SUFFIXES.sub(" ", s)
    return " ".join(s.split())
