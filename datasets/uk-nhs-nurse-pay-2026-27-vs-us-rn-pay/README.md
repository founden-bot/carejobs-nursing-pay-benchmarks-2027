---
license: cc-by-4.0
language:
- en
pretty_name: "UK NHS Nurse Pay 2026/27 vs US Registered Nurse Pay by State: Agenda for Change Bands 4 to 8a in GBP and USD"
tags:
- healthcare
- nursing
- salary
- labor-market
- open-data
---

# UK NHS Nurse Pay 2026/27 vs US Registered Nurse Pay by State: Agenda for Change Bands 4 to 8a in GBP and USD

The 2026/27 Agenda for Change pay points for nursing bands 4 to 8a in England (3.3% award) and Scotland (3.75%), converted at the ECB reference rate of 2026-12-11 (1 GBP = 1.2957 USD), beside the posted median RN pay in every US state on 2026-12-12. A Band 5 entry nurse in England earns GBP 32,073 (USD 41,557); the US posted RN median is $47.35/h.

Published by [CareJobs.Now](https://carejobs.now/), a US healthcare job board, on 2026-12-13. Figures measured 2026-12-12. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The report PDF in this dataset presents the same figures with charts and full tables.

## Files

- `nhs_afc_nursing_bands_2026_27.csv`: NHS AfC nursing pay points, England and Scotland, GBP and USD
- `us_rn_pay_vs_england_band5.csv`: US posted RN median by state, as a multiple of England Band 5 entry hourly pay
- `report.pdf`: the report, with charts and every table.

## Method

England: AfC pay points effective 1 April 2026 as published in Imperial College London's AfC 2026/27 table (https://www.imperial.ac.uk/media/imperial-college/administration-and-support-services/hr/public/pay-and-pensions/Agenda-for-Change-Payscales-2026-27.pdf); Scotland: NHS Scotland circular PCS(AFC)2026/1 (https://www.tsh.scot.nhs.uk/wp-content/uploads/2026/01/Pay-Rates-from-1-April-2026-Circular-PCSAFC2026-1-refers.pdf). Hourly = annual / (37.5 h x 52.143 weeks). USD at 1.2957 (European Central Bank reference rates (api.frankfurter.dev), 2026-12-11). US: CareJobs.Now open job postings, 2026-12-12: the posted hourly pay of every open job that states one, collected from employers' and agencies' own career sites and feeds, as the site's occupation and state pages show them. Annualised at 36 hours a week (three 12-hour shifts), 52 weeks.

## Limits

Salary only: NHS pensions, leave, unsocial-hours enhancements and the London High Cost Area Supplement, and US benefits, differentials and taxes are not included, so the ratio is a gross pay comparison, not a living-standard one. Exchange rates move. A UK nurse needs a US licence (NCLEX and a state board) and a visa to work in the US.

## Where to see the jobs behind the figures

- [Nursing jobs in the USA for international nurses](https://carejobs.now/nursing-jobs-in-usa-for-international-nurses)
- [Transfer a nursing licence to the US](https://carejobs.now/transfer-nursing-license)
- [English test scores for nurses in the USA](https://carejobs.now/english-test-scores-for-nurses-in-usa)
- [Registered nurse pay by state](https://carejobs.now/occupations/registered-nurse)

Each CSV row carries a `carejobs_page` (or `source_page`) column with the CareJobs.Now page for that state or occupation.

## Citation

CareJobs.Now (2026). *UK NHS Nurse Pay 2026/27 vs US Registered Nurse Pay by State: Agenda for Change Bands 4 to 8a in GBP and USD*. Dataset, version 2026-12-13. https://carejobs.now/nursing-jobs-in-usa-for-international-nurses. CC BY 4.0.
