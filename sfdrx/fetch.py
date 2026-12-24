"""Download the three public inputs into data/raw/<YYYY-MM-DD>/.

1. SPDR's daily all-holdings zip (one xlsx per Irish-domiciled SPDR UCITS ETF).
2. One SPDR fact sheet PDF per fund (SFDR classification, ISIN, index description).
3. Norges Bank Investment Management's public list of excluded companies.

Files already on disk are not downloaded again, so a rerun only fills gaps.
"""
from __future__ import annotations

import sys
import time
import urllib.request
import zipfile
from datetime import date
from pathlib import Path

HOLDINGS_URL = (
    "https://www.ssga.com/ie/en_gb/intermediary/library-content/products/fund-data/"
    "etfs/emea/emea-spdrs-allholdings-ie-daily.zip"
)
FACTSHEET_URL = (
    "https://www.ssga.com/ie/en_gb/intermediary/library-content/products/factsheets/"
    "etfs/emea/factsheet-emea-en_gb-{code}.pdf"
)
NBIM_URL = "https://www.nbim.no/en/responsible-investment/ethical-exclusions/exclusion-of-companies/"
UA = {"User-Agent": "Mozilla/5.0 (research script; public fund documents)"}


def _get(url: str, dest: Path, retries: int = 3) -> bool:
    if dest.exists() and dest.stat().st_size > 0:
        return True
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read()
            if not body:
                return False
            dest.write_bytes(body)
            return True
        except Exception as exc:  # noqa: BLE001  report and retry, never crash the batch
            print(f"  retry {attempt + 1} {url}: {exc}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
    return False


def fund_codes(zip_path: Path) -> list[str]:
    """'holdings-daily-emea-en-400x-gy.xlsx' -> '400x-gy' (the fact sheet code)."""
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if n.endswith(".xlsx")]
    prefix = "holdings-daily-emea-en-"
    return sorted(n[len(prefix):-5] for n in names if n.startswith(prefix))


def main(day: str | None = None) -> int:
    day = day or date.today().isoformat()
    out = Path("data/raw") / day
    (out / "factsheets").mkdir(parents=True, exist_ok=True)
    zip_path = out / "spdr_ie_all.zip"
    if not _get(HOLDINGS_URL, zip_path):
        print("holdings zip download failed", file=sys.stderr)
        return 1
    _get(NBIM_URL, out / "nbim_exclusions.html")
    codes = fund_codes(zip_path)
    missing = []
    for code in codes:
        if not _get(FACTSHEET_URL.format(code=code), out / "factsheets" / f"{code}.pdf"):
            missing.append(code)
        time.sleep(0.3)  # be polite to the provider
    print(f"{day}: {len(codes)} funds, {len(codes) - len(missing)} fact sheets, missing: {missing}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else None))
