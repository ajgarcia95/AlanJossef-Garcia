# Research paper data (housing costs, Oʻahu)

Collected by Claude on 2026-12-09 from the sources in the spec. Status column:
**to check** = Alan has not yet opened the source and confirmed the number; **checked** = confirmed by Alan.
⚠ = a problem Claude found; resolve it before using the number.

## 1. HUD Fair Market Rent, 2-bedroom, Urban Honolulu MSA (paper's Figure 2)

FY2016–FY2025 values are the "Fair Market Rent" row printed in HUD's annual HOME Program Rent Limits for Hawaii
(huduser.gov, `HOME_RentLimits_State_HI_<year>.pdf`). FY2026 is from HUD's corrected FY2026 notice in the Federal Register.

| FY | 2-BR FMR ($/month) | Source | Status |
|---|---|---|---|
| 2016 | 1,985 | HOME_RentLimits_State_HI_2016.pdf (dated 04/2016; area labeled "Honolulu, HI MSA") | checked (Alan, 2026-12-09) |
| 2017 | 1,982 | HOME_RentLimits_State_HI_2017.pdf (dated 04/2017) | checked (Alan, 2026-12-09) |
| 2018 | 2,031 | HOME_RentLimits_State_HI_2018.pdf | checked (Alan, 2026-12-09) |
| 2019 | 2,067 | HOME_RentLimits_State_HI_2019.pdf (effective June 28, 2019) | checked (Alan, 2026-12-09) |
| 2020 | 2,160 | HOME_RentLimits_State_HI_2020.pdf (effective July 1, 2020) | checked (Alan, 2026-12-09) |
| 2021 | 2,073 | HOME_RentLimits_State_HI_2021.pdf (effective June 1, 2021) | checked (Alan, 2026-12-09) |
| 2022 | 2,240 | HOME_RentLimits_State_HI_2022.pdf (effective June 15, 2022) | checked (Alan, 2026-12-09) |
| 2023 | 2,247 | HOME_RentLimits_State_HI_2023.pdf (effective June 15, 2023) | checked (Alan, 2026-12-09) |
| 2024 | 2,388 | HOME_RentLimits_State_HI_2024.pdf (effective June 1, 2024); same value in NLIHC Out of Reach 2024 | checked (Alan, 2026-12-09) |
| 2025 | 2,687 | HOME_RentLimits_State_HI_2025.pdf (effective June 1, 2025) | checked (Alan, 2026-12-09) |
| 2026 | 2,642 | Federal Register, FY2026 FMR correction notice (public-inspection.federalregister.gov/2025-18221.pdf): corrected Urban Honolulu values based on a PHA-sponsored survey | checked (Alan, 2026-12-09) |

⚠ FY2026 ($2,642) is **lower** than FY2025 ($2,687). The paper's text should acknowledge this and not say rent rose every year.
⚠ Fair Market Rent is HUD's 40th-percentile gross rent (rent + tenant-paid utilities), not the median. Label it that way.

## 2. HUD Area Median Family Income, Urban Honolulu (paper's Figure 2, 30% line)

| FY | Median family income ($) | Source | Status |
|---|---|---|---|
| 2016 | 87,900 | HUD FY2016 Income Limits, Hawaii (huduser.gov/portal/datasets/il/il16/FY16-IL-hi.pdf), "FY 2016 MFI: 87900" for Honolulu, HI MSA | checked (Alan, 2026-12-09) |
| 2017 | 86,600 | Hawaii News Now (Apr 25, 2017) and Star-Advertiser reporting HUD's figure | checked (Alan, 2026-12-09) |
| 2018 | 96,000 | HUD Comprehensive Housing Market Analysis, Urban Honolulu, 2019 (Table 5); HHFDC 2018 income schedule | checked (Alan, 2026-12-09) |
| 2019 | 99,000 | HUD Comprehensive Housing Market Analysis, Urban Honolulu, 2021 (median income table) | checked (Alan, 2026-12-09) |
| 2020 | 101,600 | HUD FY2020 Income Limits Documentation System printout for Urban Honolulu (posted by HCDA) | checked (Alan, 2026-12-09) |
| 2021 | 106,000 | HUD FY2021 Income Limits Documentation System printout (posted by HCDA) | checked (Alan, 2026-12-09) |
| 2022 | 113,300 | HCDA 2022 AMI Income Limits (100% AMI, family of four) | checked (Alan, 2026-12-09) |
| 2023 | 121,400 | HUD Income Limits Documentation System, Urban Honolulu MSA (looked up by Alan) | checked (Alan, 2026-12-09) |
| 2024 | 120,100 | NLIHC Out of Reach 2024 (Urban Honolulu MSA AMI) | checked (Alan, 2026-12-09) |
| 2025 | 129,300 | City & County of Honolulu, Dept. of Land Management, Income Guidelines page ("2025 median family income of $129,300") | checked (Alan, 2026-12-09) |
| 2026 | 133,400 | HHFDC Honolulu County 2026 guidelines ("Median $133,400"); HCDA 2026 AMI (100%, 4-person) | checked (Alan, 2026-12-09) |

Note: the City's DPP "100% of median" table shows a higher number ($154,000 for 2026) because it includes HUD's high-housing-cost adjustment. Use HUD's median family income above, not the DPP table.

30% line formula: 30% × median family income ÷ 12 = affordable monthly rent.

## 3. Median household income, Honolulu County (paper's Figure 3)

⚠ The spec says ACS 1-year estimates. Claude could not pull those (Census's data API needs a key, and data.census.gov does not load in Claude's tools).
The series below is the Census **SAIPE** estimate (Small Area Income and Poverty Estimates), from FRED series MHIHI15003A052NCEN. It has 2020 but stops at 2024. Alan chose SAIPE 2016–2024 (2026-12-09); the spec was updated to match.

| Year | Median household income ($) | Status |
|---|---|---|
| 2016 | 80,012 | checked (Alan, 2026-12-09) |
| 2017 | 80,947 | checked on FRED (Alan, 2026-12-09); the 2019 State Data Book shows an earlier estimate of 79,642 |
| 2018 | 83,695 | checked (Alan, 2026-12-09) |
| 2019 | 86,946 | checked (Alan, 2026-12-09; matches State Data Book 2022, Table 13.23) |
| 2020 | 89,584 | checked (Alan, 2026-12-09; matches State Data Book 2023, Table 13.24) |
| 2021 | 90,176 | checked (Alan, 2026-12-09) |
| 2022 | 96,304 | checked (Alan, 2026-12-09; matches State Data Book 2023, Table 13.24) |
| 2023 | 102,382 | checked (Alan, 2026-12-09) |
| 2024 | 104,305 | checked (Alan, 2026-12-09) |

Source: U.S. Census Bureau, Small Area Income and Poverty Estimates, retrieved from FRED (fred.stlouisfed.org/series/MHIHI15003A052NCEN).

## 4. Oʻahu median single-family resale price (paper's Figure 3)

Source: Honolulu Board of REALTORS®, Annual Residential Resales Data for Oahu (hicentral.com/pdf/annsales.pdf).

| Year | Median price ($) | Cross-check | Status |
|---|---|---|---|
| 2016 | 735,000 | State Data Book Table 21.32 | checked (Alan, 2026-12-09) |
| 2017 | 755,000 | State Data Book 2020, Table 21.33 | checked (Alan, 2026-12-09) |
| 2018 | 790,000 | State Data Book 2020, Table 21.33 | checked (Alan, 2026-12-09) |
| 2019 | 789,000 | State Data Book 2020, Table 21.33 | checked (Alan, 2026-12-09) |
| 2020 | 830,000 | State Data Book 2020, Table 21.33 | checked (Alan, 2026-12-09) |
| 2021 | 990,000 | none yet | checked (Alan, 2026-12-09) |
| 2022 | 1,105,000 | State Data Book 2022, Table 21.32 | checked (Alan, 2026-12-09) |
| 2023 | 1,050,000 | HBR 2024 year-end release | checked (Alan, 2026-12-09) |
| 2024 | 1,100,000 | HBR 2024 year-end release | checked (Alan, 2026-12-09) |
| 2025 | 1,139,000 | HBR 2025 year-end release | checked (Alan, 2026-12-09) |

## 5. Context claims (from the brief)

| Claim in brief | What the source actually says | Source | Status |
|---|---|---|---|
| "64,500-unit statewide deficit by end of 2027" | ⚠ The exact figure is **64,490** units needed statewide for 2023–2027 (current plus pent-up demand). It comes from the **HHFDC 2024 Hawaiʻi Housing Planning Study**, not UHERO or the DBEDT demand report. HHFDC's 2019 study had estimated 50,156 for 2020–2025 | HHFDC HHPS landing page (dbedt.hawaii.gov/hhfdc/hhps-landing-page/); 2024 HHPS slide deck (May 8, 2025) | checked (Alan, 2026-12-09) |
| Urban Hawaiʻi prices outpacing the U.S. | Urban Hawaii CPI-U up **5.2%** for the year ending September 2026 (shelter +4.2%); U.S. city average up **3.7%** for the 12 months ending September 2026 | BLS, CPI Honolulu Area, September 2026 (released Oct 14, 2026); BLS CPI news release, September 2026 (Oct 14, 2026) | checked (Alan, 2026-12-09) |
| Overcrowding | Honolulu County: 3.7% of occupied units have more than 1.5 occupants per room (2018–2022 ACS 5-year average) | State of Hawaii Data Book 2023, Table 21.17 (from Census ACS) | checked (Alan, 2026-12-09); keeping it |
| Groceries above U.S. norm | Alan cut this in the spec (no source) | n/a | cut |

Note: BLS could not publish 12-month changes for October 2026 because October 2025 data were not collected (shutdown). Use September 2026 for both CPI figures.

## 6. Evidence for the recommendation and objection (UHERO upzoning brief)

Source: Steven Bond-Smith, "Brief: What if Honolulu upzoned everywhere? Lessons for solving a housing crisis from Aotearoa," UHERO, September 10, 2026.
https://uhero.hawaii.edu/brief-what-if-honolulu-upzoned-everywhere-lessons-for-solving-a-housing-crisis-from-aotearoa/

| Point | What the brief says | Status |
|---|---|---|
| What Auckland did | Nov 2016 Unitary Plan lifted density caps on about three-quarters of residential land (multiple dwellings per lot; taller apartments in select transit corridors) | checked (Alan, 2026-12-10) |
| Construction response | Permits about 80% above trend; growth on upzoned land, little change on non-upzoned land | checked (Alan, 2026-12-10) |
| Rents | At six years, 2-BR rents 14–22% below the no-reform path; real rents up about 2% over seven years vs. an estimated 18–30% without reform | checked (Alan, 2026-12-10) |
| Honolulu estimate (2032) | About 9,700 additional completed homes; about 5,000 aging single-family lots redeveloped into about 15,000 homes; 2-BR rent $2,303 status quo vs. $1,981 (14% lower, conservative) | checked (Alan, 2026-12-10) |
| Infrastructure | Water, sewer and utility capacity can bind after rezoning; Oʻahu water comes from a finite aquifer; author argues building capacity ahead of demand is the cheaper mistake | checked (Alan, 2026-12-10) |
| Transit | Honolulu's TOD districts near Skyline stations already allow more density, but only through case-by-case permits, and take-up has been limited | checked (Alan, 2026-12-10) |
| Permitting speed | Median permit time about 9.5 months in 2024 | checked (Alan, 2026-12-10) |
| Neighborhood objections | Usually come from current residents (home values, neighborhood character); brief argues many owners of underbuilt lots would gain value | checked (Alan, 2026-12-10) |
| Traffic | The brief does not discuss traffic | n/a |
| Auckland price-to-income | Real house prices roughly flat; the median multiple (price ÷ income) fell from about 10.0 to 8.2 | checked (Alan, 2026-12-10) |

## 7. Lower-wage renters (instructor question 1, 2026-12-10)

| Point | Value | Source | Status |
|---|---|---|---|
| Housing wage, 2-BR, Urban Honolulu MSA | $50.81/hour (full-time wage needed to afford the FY2026 2-BR FMR at 30% of income) | NLIHC, Out of Reach 2026, Hawaii page ("Most Expensive Areas") | checked (Alan, 2026-12-10) |
| Average renter wage, Hawaii (statewide) | $22.81/hour | NLIHC, Out of Reach 2026, Hawaii State Facts | checked (Alan, 2026-12-10) |
| Rent affordable with a full-time job at the mean renter wage (statewide) | $1,186/month | NLIHC, Out of Reach 2026, Hawaii State Facts | checked (Alan, 2026-12-10) |
| Rent a "very low-income" family (50% of HUD median family income) can afford, FY2026 | $1,668/month (0.30 × 0.50 × $133,400 ÷ 12) | Computed from the verified FY2026 HUD median family income above | computed from checked data |

## 8. Outside demand and interest rates (draft 2 critique, 2026-12-10)

| Point | Value | Source | Status |
|---|---|---|---|
| Honolulu County home sales by buyer origin, 2024 | 11,396 sales: 9,244 local, 1,752 mainland, 400 foreign. Non-local = 2,152 (about 19%) | State of Hawaii Data Book 2024, Table 21.39 (Title Guaranty of Hawaii data; DBEDT calculations). files.hawaii.gov/dbedt/economic/databook/2024-individual/21/213924.pdf | checked (Alan, 2026-12-11) |
| Same, 2023 | 9,851 sales: 7,880 local, 1,599 mainland, 372 foreign. Non-local = 1,971 (about 20%) | Same table | checked (Alan, 2026-12-11) |
| Vacation rentals, share of housing stock, 2025 | Honolulu 2.5% (vs. Kauaʻi 20%, Maui County 15%, Hawaiʻi County 9%); about 34,500 advertised vacation rentals statewide | UHERO, The Hawaiʻi Housing Factbook 2026 (Tyndall, Gordner, Inafuku & Park, May 7, 2026) | not used in the paper |
| 30-year fixed mortgage rate, annual average | 2021: 2.96%; 2022: 5.34%; 2023: 6.81% | Freddie Mac Primary Mortgage Market Survey (FRED series MORTGAGE30US, set frequency to Annual). Confirmed on FRED by Alan | checked (Alan, 2026-12-11) |

⚠ Outside demand on Oʻahu is real but smaller than on the neighbor islands: about 4 in 5 Oʻahu buyers are local, and vacation rentals are 2.5% of Honolulu's housing stock.
