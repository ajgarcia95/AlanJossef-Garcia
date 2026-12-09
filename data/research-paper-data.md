# Research paper data (housing costs, Oʻahu)

Collected by Claude on 2026-12-09 from the sources in the spec. Status column:
**to check** = Alan has not yet opened the source and confirmed the number; **checked** = confirmed by Alan.
⚠ = a problem Claude found; resolve it before using the number.

## 1. HUD Fair Market Rent, 2-bedroom, Urban Honolulu MSA (Figure 1)

FY2016–FY2025 values are the "Fair Market Rent" row printed in HUD's annual HOME Program Rent Limits for Hawaii
(huduser.gov, `HOME_RentLimits_State_HI_<year>.pdf`). FY2026 is from HUD's corrected FY2026 notice in the Federal Register.

| FY | 2-BR FMR ($/month) | Source | Status |
|---|---|---|---|
| 2016 | 1,985 | HOME_RentLimits_State_HI_2016.pdf (dated 04/2016; area labeled "Honolulu, HI MSA") | to check |
| 2017 | 1,982 | HOME_RentLimits_State_HI_2017.pdf (dated 04/2017) | to check |
| 2018 | 2,031 | HOME_RentLimits_State_HI_2018.pdf | to check |
| 2019 | 2,067 | HOME_RentLimits_State_HI_2019.pdf (effective June 28, 2019) | to check |
| 2020 | 2,160 | HOME_RentLimits_State_HI_2020.pdf (effective July 1, 2020) | to check |
| 2021 | 2,073 | HOME_RentLimits_State_HI_2021.pdf (effective June 1, 2021) | to check |
| 2022 | 2,240 | HOME_RentLimits_State_HI_2022.pdf (effective June 15, 2022) | to check |
| 2023 | 2,247 | HOME_RentLimits_State_HI_2023.pdf (effective June 15, 2023) | to check |
| 2024 | 2,388 | HOME_RentLimits_State_HI_2024.pdf (effective June 1, 2024); same value in NLIHC Out of Reach 2024 | to check |
| 2025 | 2,687 | HOME_RentLimits_State_HI_2025.pdf (effective June 1, 2025) | to check |
| 2026 | 2,642 | Federal Register, FY2026 FMR correction notice (public-inspection.federalregister.gov/2025-18221.pdf): corrected Urban Honolulu values based on a PHA-sponsored survey | to check |

⚠ FY2026 ($2,642) is **lower** than FY2025 ($2,687). The paper's text should acknowledge this and not say rent rose every year.
⚠ Fair Market Rent is HUD's 40th-percentile gross rent (rent + tenant-paid utilities), not the median. Label it that way.

## 2. HUD Area Median Family Income, Urban Honolulu (Figure 1, 30% line)

| FY | Median family income ($) | Source | Status |
|---|---|---|---|
| 2016 | 87,900 | HUD FY2016 Income Limits, Hawaii (huduser.gov/portal/datasets/il/il16/FY16-IL-hi.pdf), "FY 2016 MFI: 87900" for Honolulu, HI MSA | to check |
| 2017 | 86,600 | ⚠ Secondary only: Hawaii News Now (Apr 25, 2017) and Star-Advertiser reporting HUD's figure. Find the HUD document | to check |
| 2018 | 96,000 | HUD Comprehensive Housing Market Analysis, Urban Honolulu, 2019 (Table 5); HHFDC 2018 income schedule | to check |
| 2019 | 99,000 | HUD Comprehensive Housing Market Analysis, Urban Honolulu, 2021 (median income table) | to check |
| 2020 | 101,600 | HUD FY2020 Income Limits Documentation System printout for Urban Honolulu (posted by HCDA) | to check |
| 2021 | 106,000 | ⚠ HUD FY2021 Income Limits Documentation System printout (posted by HCDA); its footer says "FY2020," so confirm the year | to check |
| 2022 | 113,300 | HCDA 2022 AMI Income Limits (100% AMI, family of four) | to check |
| 2023 | ⚠ not found | A DHHL exhibit labeled 2023 also shows $113,300 (same as 2022). Look up FY2023 in HUD's Income Limits Documentation System | to check |
| 2024 | 120,100 | ⚠ Secondary: NLIHC Out of Reach 2024 (Urban Honolulu MSA AMI). Confirm in HUD's system | to check |
| 2025 | 129,300 | City & County of Honolulu, Dept. of Land Management, Income Guidelines page ("2025 median family income of $129,300") | to check |
| 2026 | 133,400 | HHFDC Honolulu County 2026 guidelines ("Median $133,400"); HCDA 2026 AMI (100%, 4-person) | to check |

Note: the City's DPP "100% of median" table shows a higher number ($154,000 for 2026) because it includes HUD's high-housing-cost adjustment. Use HUD's median family income above, not the DPP table.

30% line formula: 30% × median family income ÷ 12 = affordable monthly rent.

## 3. Median household income, Honolulu County (Figure 2)

⚠ The spec says ACS 1-year estimates. Claude could not pull those (Census's data API needs a key, and data.census.gov does not load in Claude's tools).
The series below is the Census **SAIPE** estimate (Small Area Income and Poverty Estimates), from FRED series MHIHI15003A052NCEN. It has 2020 but stops at 2024. Alan chose SAIPE 2016–2024 (2026-12-09); the spec was updated to match.

| Year | Median household income ($) | Status |
|---|---|---|
| 2016 | 80,012 | to check |
| 2017 | 80,947 | ⚠ the 2019 State Data Book (Table 13.23) shows 79,642 for 2017. Check FRED/Census |
| 2018 | 83,695 | to check |
| 2019 | 86,946 | to check (matches State Data Book 2022, Table 13.23) |
| 2020 | 89,584 | to check (matches State Data Book 2023, Table 13.24) |
| 2021 | 90,176 | to check |
| 2022 | 96,304 | to check (matches State Data Book 2023, Table 13.24) |
| 2023 | 102,382 | to check |
| 2024 | 104,305 | to check |

Source: U.S. Census Bureau, Small Area Income and Poverty Estimates, retrieved from FRED (fred.stlouisfed.org/series/MHIHI15003A052NCEN).

## 4. Oʻahu median single-family resale price (Figure 2)

Source: Honolulu Board of REALTORS®, Annual Residential Resales Data for Oahu (hicentral.com/pdf/annsales.pdf).

| Year | Median price ($) | Cross-check | Status |
|---|---|---|---|
| 2016 | 735,000 | State Data Book Table 21.32 | to check |
| 2017 | 755,000 | State Data Book 2020, Table 21.33 | to check |
| 2018 | 790,000 | State Data Book 2020, Table 21.33 | to check |
| 2019 | 789,000 | State Data Book 2020, Table 21.33 | to check |
| 2020 | 830,000 | State Data Book 2020, Table 21.33 | to check |
| 2021 | 990,000 | none yet | to check |
| 2022 | 1,105,000 | State Data Book 2022, Table 21.32 | to check |
| 2023 | 1,050,000 | HBR 2024 year-end release | to check |
| 2024 | 1,100,000 | HBR 2024 year-end release | to check |
| 2025 | 1,139,000 | HBR 2025 year-end release | to check |

## 5. Context claims (from the brief)

| Claim in brief | What the source actually says | Source | Status |
|---|---|---|---|
| "64,500-unit statewide deficit by end of 2027" | ⚠ The exact figure is **64,490** units needed statewide for 2023–2027 (current plus pent-up demand). It comes from the **HHFDC 2024 Hawaiʻi Housing Planning Study**, not UHERO or the DBEDT demand report. HHFDC's 2019 study had estimated 50,156 for 2020–2025 | HHFDC HHPS landing page (dbedt.hawaii.gov/hhfdc/hhps-landing-page/); 2024 HHPS slide deck (May 8, 2025) | to check |
| Urban Hawaiʻi prices outpacing the U.S. | Urban Hawaii CPI-U up **5.2%** for the year ending September 2026 (shelter +4.2%); U.S. city average up **3.7%** for the 12 months ending September 2026 | BLS, CPI Honolulu Area, September 2026 (released Oct 14, 2026); BLS CPI news release, September 2026 (Oct 14, 2026) | to check |
| Overcrowding | Honolulu County: 3.7% of occupied units have more than 1.5 occupants per room (2018–2022 ACS 5-year average) | State of Hawaii Data Book 2023, Table 21.17 (from Census ACS) | to check (or cut) |
| Groceries above U.S. norm | Alan cut this in the spec (no source) | n/a | cut |

Note: BLS could not publish 12-month changes for October 2026 because October 2025 data were not collected (shutdown). Use September 2026 for both CPI figures.
