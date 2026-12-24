import pandas as pd

from sfdrx.pipeline import fund_checks, holding_checks, match_exclusions
from sfdrx.sources import esg_style_name, norm_name, parse_factsheet, parse_nbim

FACTSHEET = """State Street SPDR S&P 400 U.S. Mid Cap Leaders UCITS ETF (Acc)
Fact Sheet Equity
Index Description
The index measures mid cap equities while excluding companies involved in controversial
weapons, thermal coal and tobacco, and companies failing the UN Global Compact principles.
Tax Status
As standard ...
SFDR Fund Classification SFDR - Article 8
Domicile Ireland
"""

NBIM = """<table><tr><td>Company</td><td></td><td>Category</td><td>Criterion</td><td>Decision</td><td>Date</td></tr>
<tr><td>AES Andes SA</td><td>Former AES Gener</td><td>Product-based&nbsp;</td>
<td>Production of coal or coal-based energy</td><td>Exclusion</td><td>14.04.2016</td></tr>
<tr><td>Altria Group Inc</td><td>&nbsp;</td><td>Product-based</td><td>Production of tobacco</td>
<td>Exclusion</td><td>31.12.2009</td></tr>
<tr><td>Vedanta Ltd</td><td>&nbsp;</td><td>Conduct-based</td><td>Severe environmental damage</td>
<td>Exclusion</td><td>06.10.2007</td></tr></table>"""


def test_parse_factsheet_reads_sfdr_and_exclusions():
    f = parse_factsheet(FACTSHEET, "400x-gy")
    assert f["sfdr_article"] == 8
    assert f["stated_exclusions"] == "controversial_weapons,thermal_coal,tobacco,ungc_conduct"


def test_parse_factsheet_without_sfdr_line():
    f = parse_factsheet("Index Description\nA broad commodity index.\nTax Status\n", "come-im")
    assert f["sfdr_article"] is None
    assert f["stated_exclusions"] == ""


def test_parse_nbim_rows_and_themes():
    n = parse_nbim(NBIM)
    assert list(n["company"]) == ["AES Andes SA", "Altria Group Inc", "Vedanta Ltd"]
    assert n.loc[0, "former_name"] == "AES Gener"
    assert list(n["theme"]) == ["thermal_coal", "tobacco", "ungc_conduct"]


def test_norm_name_strips_legal_suffixes_but_keeps_group():
    assert norm_name("AES Corp/The") == norm_name("AES CORP")
    assert norm_name("Altria Group Inc.") == norm_name("Altria Group Inc")
    # 'Vector Ltd' (a utility) must not match 'Vector Group Ltd' (tobacco).
    assert norm_name("VECTOR LTD COMMON STOCK") != norm_name("Vector Group Ltd")
    assert norm_name(None) == "" and norm_name(float("nan")) == ""


def test_esg_style_name():
    assert esg_style_name("SPDR MSCI World Climate Paris Aligned UCITS ETF")
    assert not esg_style_name("SPDR S&P 500 UCITS ETF")


def _funds():
    return pd.DataFrame([
        {"fund_isin": "IE0000000001", "fund_name": "Leaders ETF", "sfdr_article": 8,
         "stated_exclusions": "thermal_coal,tobacco", "esg_name": True, "factsheet": True},
        {"fund_isin": "IE0000000002", "fund_name": "Plain ETF", "sfdr_article": None,
         "stated_exclusions": "", "esg_name": False, "factsheet": True},
        {"fund_isin": "IE0000000003", "fund_name": "Climate ETF", "sfdr_article": None,
         "stated_exclusions": "", "esg_name": True, "factsheet": True},
        {"fund_isin": "IE0000000004", "fund_name": "Missing ETF", "sfdr_article": None,
         "stated_exclusions": "", "esg_name": False, "factsheet": False},
    ])


def test_fund_checks():
    checks = {(c["fund_name"], c["check"]) for c in fund_checks(_funds())}
    assert ("Climate ETF", "esg_name_without_art8") in checks
    assert ("Plain ETF", "sfdr_not_disclosed") in checks
    assert ("Missing ETF", "factsheet_unavailable") in checks
    assert not any(name == "Leaders ETF" for name, _ in checks)


def test_holding_checks_severity():
    holdings = pd.DataFrame([
        {"fund_isin": "IE0000000001", "security_name": "Altria Group Inc.", "isin": "US02209S1033",
         "weight_pct": 0.4, "asset_class": "Equity"},
        {"fund_isin": "IE0000000001", "security_name": "Vedanta Limited", "isin": "INE205A01025",
         "weight_pct": 0.1, "asset_class": "Equity"},
        {"fund_isin": "IE0000000002", "security_name": "Altria Group Inc", "isin": "US02209S1033",
         "weight_pct": 0.5, "asset_class": "Equity"},
    ])
    matches = match_exclusions(holdings, parse_nbim(NBIM))
    out = {(o["fund_name"], o["holding"]): o["severity"] for o in holding_checks(matches, _funds())}
    # Art 8 fund that says it excludes tobacco and holds Altria -> HIGH.
    assert out[("Leaders ETF", "Altria Group Inc.")] == "HIGH"
    # Art 8 fund holding a company listed for a theme it does not claim -> LOW note.
    assert out[("Leaders ETF", "Vedanta Limited")] == "LOW"


def test_conduct_screen_disagreement_is_medium():
    funds = _funds()
    funds.loc[0, "stated_exclusions"] = "tobacco,ungc_conduct"
    holdings = pd.DataFrame([{"fund_isin": "IE0000000001", "security_name": "Vedanta Ltd", "isin": None,
                              "weight_pct": 0.2, "asset_class": "Equity"}])
    out = holding_checks(match_exclusions(holdings, parse_nbim(NBIM)), funds)
    assert [(o["check"], o["severity"]) for o in out] == [("conduct_screen_disagreement", "MEDIUM")]
    # Article 6 fund with no stated exclusions -> nothing to flag.
    assert ("Plain ETF", "Altria Group Inc") not in out
