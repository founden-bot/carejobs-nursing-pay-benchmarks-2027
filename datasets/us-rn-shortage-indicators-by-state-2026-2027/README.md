---
license: cc-by-4.0
language:
- en
pretty_name: "US Registered Nurse Shortage Indicators by State, 2026-2027: Openings per 1,000 RNs, Pay Pressure, Shortage Areas, Compact and Staffing Laws"
tags:
- healthcare
- nursing
- salary
- labor-market
- open-data
---

# US Registered Nurse Shortage Indicators by State, 2026-2027: Openings per 1,000 RNs, Pay Pressure, Shortage Areas, Compact and Staffing Laws

Where the US nursing shortage shows up, state by state, from measured data only: open RN jobs on CareJobs.Now per 1,000 employed RNs (2026-12-12), how far posted RN pay runs above the BLS May 2025 median (pay pressure), the share of hospitals in a federal health professional shortage area (HRSA HPSA), Nurse Licensure Compact status and state staffing laws. Nationally BLS projects RN employment to grow 5.6% from 2025 to 2035 with 180,800 openings a year.

Published by [CareJobs.Now](https://carejobs.now/), a US healthcare job board, on 2026-12-13. Figures measured 2026-12-12. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The report PDF in this dataset presents the same figures with charts and full tables.

## Files

- `rn_shortage_indicators_by_state.csv`: one row per state and DC
- `report.pdf`: the report, with charts and every table.

## Method

Openings: every open job on CareJobs.Now classified as SOC 29-1141 (registered nurses, all specialties) on 2026-12-12, divided by BLS May 2025 RN employment in the state. Pay pressure: posted RN median over BLS median. Shortage areas: hospitals in the CMS FY2027 occupational mix survey located in a HRSA primary care or mental health HPSA (HRSA data download, https://data.hrsa.gov/data/download, processed 2026-11-30). Compact: NCSBN map read 2026-11-09. Staffing laws: statutes read 2026-11-09. Projections: BLS Employment Projections 2025-2035.

## Limits

Openings per 1,000 RNs measures posted demand visible on one job board, so it is an index of relative demand between states, not a count of vacancies; large systems that post one ad for many openings are undercounted. HPSAs designate primary care and mental health shortages, not nursing shortages directly. No figure here is a forecast of future supply.

## Where to see the jobs behind the figures

- [Nursing job statistics](https://carejobs.now/nursing-job-statistics)
- [Nurse compact states](https://carejobs.now/nurse-compact-states)
- [Nurse-to-patient ratio laws](https://carejobs.now/nurse-to-patient-ratios)
- [Nursing jobs by state](https://carejobs.now/states)

Each CSV row carries a `carejobs_page` (or `source_page`) column with the CareJobs.Now page for that state or occupation.

## Citation

CareJobs.Now (2026). *US Registered Nurse Shortage Indicators by State, 2026-2027: Openings per 1,000 RNs, Pay Pressure, Shortage Areas, Compact and Staffing Laws*. Dataset, version 2026-12-13. https://carejobs.now/nursing-job-statistics. CC BY 4.0.
