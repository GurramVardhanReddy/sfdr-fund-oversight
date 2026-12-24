# Responsible investment oversight pack: SPDR UCITS ETFs (2026-12-24)

Public data only: SPDR daily holdings, SPDR fact sheets (SFDR classification and index description) and Norges Bank Investment Management's exclusion list as an independent reference screen. Exceptions are prompts for review, not findings of breach: index providers use their own revenue thresholds and data.

## Summary
- Funds in the holdings file: 183; fact sheets parsed: 178
- Holding lines: 171,324
- SFDR classification (0 = not disclosed): {0: 155, 8: 23}
- NBIM reference entries: 201 ({'ungc_conduct': 80, 'thermal_coal': 77, 'tobacco': 19, 'controversial_weapons': 16, 'other': 9})
- Holding lines matching an NBIM entry: 1241
- Exceptions: {'INFO': 160, 'MEDIUM': 22, 'LOW': 18, 'HIGH': 4}
- Load errors: 0

## HIGH: review first
| fund_name | sfdr_article | check | detail |
|---|---|---|---|
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | holds_company_in_stated_exclusion | Fund says it excludes thermal coal; holds NRG Energy Inc. (0.016%), on NBIM's list for: Production of coal or coal-based energy. Check the index provider's own screen (revenue thresholds differ) before escalating. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | holds_company_in_stated_exclusion | Fund says it excludes controversial weapons; holds Jacobs Solutions Inc. (0.105%), on NBIM's list for: Production of nuclear weapons. Check the index provider's own screen (revenue thresholds differ) before escalating. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | holds_company_in_stated_exclusion | Fund says it excludes thermal coal; holds Xcel Energy Inc. (0.041%), on NBIM's list for: Production of coal or coal-based energy. Check the index provider's own screen (revenue thresholds differ) before escalating. |
| State Street® SPDR® MSCI Resilient Future UCITS ETF (Acc) | 8 | holds_company_in_stated_exclusion | Fund says it excludes thermal coal; holds SDIC Power Holdings Co. Ltd. Class A (0.039%), on NBIM's list for: Production of coal or coal-based energy. Check the index provider's own screen (revenue thresholds differ) before escalating. |

## MEDIUM
| fund_name | sfdr_article | check | detail |
|---|---|---|---|
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Barrick Mining Corporation (0.232%), which NBIM excludes for: Severe environmental damage. Ask the index provider for its current assessment of this company. |
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Toronto-Dominion Bank (0.222%), which NBIM excludes for: Gross corruption or other serious financial crime. Ask the index provider for its current assessment of this company. |
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Bank Hapoalim BM (0.209%), which NBIM excludes for: Serious violations of individuals' rights in situations of war or conflict. Ask the index provider for its current assessment of this company. |
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Caterpillar Inc. (0.206%), which NBIM excludes for: Serious violations of individuals' rights in situations of war or conflict. Ask the index provider for its current assessment of this company. |
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds PT Astra International Tbk (0.094%), which NBIM excludes for: Severe environmental damage. Ask the index provider for its current assessment of this company. |
| State Street Global High Yield Bond Screened Index Fund - UCITS ETF | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Toronto-Dominion Bank (0.241%), which NBIM excludes for: Gross corruption or other serious financial crime. Ask the index provider for its current assessment of this company. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Caterpillar Inc. (0.192%), which NBIM excludes for: Serious violations of individuals' rights in situations of war or conflict. Ask the index provider for its current assessment of this company. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Barrick Mining Corporation (0.161%), which NBIM excludes for: Severe environmental damage. Ask the index provider for its current assessment of this company. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Bank Hapoalim BM (0.138%), which NBIM excludes for: Serious violations of individuals' rights in situations of war or conflict. Ask the index provider for its current assessment of this company. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Sumitomo Corporation (0.070%), which NBIM excludes for: Serious violations of individuals' rights in situations of war or conflict. Ask the index provider for its current assessment of this company. |
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Elbit Systems Ltd (0.063%), which NBIM excludes for: Other particularly serious violations of fundamental ethical norms. Ask the index provider for its current assessment of this company. |
| State Street® SPDR® Bloomberg U.S. Corporate Scored EUR Hdg UCITS ETF (Acc) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® Bloomberg U.S. High Yield Corporate Scored EUR Hdg UCITS ETF (Acc) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® Bloomberg U.S. High Yield Corporate Scored UCITS ETF (Acc) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® Bloomberg U.S. High Yield Corporate Scored UCITS ETF (Dist) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® S&P® 500 Leaders UCITS ETF (Acc) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® S&P® Euro Dividend Aristocrats Screened UCITS ETF (Dist) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® S&P® Global Dividend Aristocrats Screened UCITS ETF (Dist) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® S&P® U.S. Dividend Aristocrats Screened UCITS ETF (Dist) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® SPDR® STOXX Europe 600 SRI UCITS ETF (Acc) | 8 | art8_exclusions_not_specified | Article 8 fund whose fact sheet describes its screens only in general terms (e.g. 'controversial business activities' or 'ESG criteria'), so the specific exclusions cannot be checked from it; obtain the index methodology or the SFDR pre-contractual annex. |
| State Street® World Small Cap Enhanced Active Equity UCITS ETF (Acc) | 8 | conduct_screen_disagreement | Fund screens on UN Global Compact principles; holds Paz Retail and Energy Ltd (0.024%), which NBIM excludes for: Serious violations of individuals' rights in situations of war or conflict. Ask the index provider for its current assessment of this company. |

## Funds by exception count
| fund_name | sfdr_article | stated_exclusions | HIGH | MEDIUM | LOW |
|---|---|---|---|---|---|
| State Street Global Screened Enhanced Equity Fund - UCITS ETF | 8 | controversial_weapons,thermal_coal,tobacco,ungc_conduct | 2 | 6 | 0 |
| State Street All World Enhanced Active Equity UCITS ETF (Acc) | 8 | controversial_weapons,thermal_coal,tobacco,ungc_conduct | 1 | 5 | 0 |
| State Street® SPDR® MSCI Resilient Future UCITS ETF (Acc) | 8 | controversial_weapons,thermal_coal,tobacco | 1 | 0 | 0 |
| State Street® SPDR® S&P® 500 Leaders UCITS ETF (Acc) | 8 |  | 0 | 1 | 3 |
| State Street® SPDR® S&P® U.S. Dividend Aristocrats Screened UCITS ETF (Dist) | 8 |  | 0 | 1 | 1 |
| State Street Global High Yield Bond Screened Index Fund - UCITS ETF | 8 |  | 0 | 1 | 0 |
| State Street® SPDR® Bloomberg U.S. High Yield Corporate Scored UCITS ETF (Acc) | 8 |  | 0 | 1 | 0 |
| State Street® SPDR® Bloomberg U.S. High Yield Corporate Scored EUR Hdg UCITS ETF (Acc) | 8 |  | 0 | 1 | 0 |
| State Street® World Small Cap Enhanced Active Equity UCITS ETF (Acc) | 8 | controversial_weapons,thermal_coal,tobacco,ungc_conduct | 0 | 1 | 0 |
| State Street® SPDR® Bloomberg U.S. High Yield Corporate Scored UCITS ETF (Dist) | 8 |  | 0 | 1 | 0 |
| State Street® SPDR® Bloomberg U.S. Corporate Scored EUR Hdg UCITS ETF (Acc) | 8 |  | 0 | 1 | 0 |
| State Street® SPDR® S&P® Global Dividend Aristocrats Screened UCITS ETF (Dist) | 8 |  | 0 | 1 | 0 |
| State Street® SPDR® S&P® Euro Dividend Aristocrats Screened UCITS ETF (Dist) | 8 |  | 0 | 1 | 0 |
| State Street® SPDR® STOXX Europe 600 SRI UCITS ETF (Acc) | 8 |  | 0 | 1 | 0 |
| State Street Emerging Markets Screened Enhanced Equity Fund - UCITS ETF | 8 | controversial_weapons | 0 | 0 | 13 |
| State Street Europe Screened Enhanced Equity Fund - UCITS ETF | 8 | controversial_weapons | 0 | 0 | 1 |
| State Street® SPDR® S&P® 400 U.S. Mid Cap Leaders UCITS ETF (Acc) | 8 | controversial_weapons,thermal_coal,tobacco,ungc_conduct | 0 | 0 | 0 |
| comdirect S&P All World State Street UCITS ETF (Acc) |  |  | 0 | 0 | 0 |
| State Street® SPDR® Commodity EUR Hdg UCITS ETF (Acc) |  |  | 0 | 0 | 0 |
| State Street® SPDR® S&P Europe Defense Vision UCITS ETF (Acc) |  |  | 0 | 0 | 0 |
| State Street® Blackstone Euro AAA CLO UCITS ETF (Dist) |  |  | 0 | 0 | 0 |
| State Street® Blackstone Euro AAA CLO GBP Hdg UCITS ETF (Dist) |  |  | 0 | 0 | 0 |
| State Street® SPDR® MSCI Europe UCITS ETF |  |  | 0 | 0 | 0 |
| State Street® SPDR® Bloomberg U.S. TIPS EUR Hdg UCITS ETF (Acc) |  |  | 0 | 0 | 0 |
| State Street® SPDR® FTSE Global Convertible Bond CHF Hdg UCITS ETF (Acc) |  |  | 0 | 0 | 0 |

