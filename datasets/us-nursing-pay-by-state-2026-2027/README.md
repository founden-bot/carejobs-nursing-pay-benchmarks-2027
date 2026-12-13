---
license: cc-by-4.0
language:
- en
pretty_name: "US Nursing Pay Benchmark by State, 2026-2027: Posted Hourly Pay for RNs, LPNs, CNAs and NPs"
tags:
- healthcare
- nursing
- salary
- labor-market
- open-data
---

# US Nursing Pay Benchmark by State, 2026-2027: Posted Hourly Pay for RNs, LPNs, CNAs and NPs

What US employers and agencies are posting for nurses right now, state by state: the posted hourly pay range (25th percentile, median, 75th percentile) of 137,714 open nursing jobs on CareJobs.Now on 2026-12-12, beside the BLS May 2025 median for the same occupation and state, plus the national posted pay of 20 nursing specialties. A benchmark for 2027 offers, raises and contract negotiations.

Published by [CareJobs.Now](https://carejobs.now/), a US healthcare job board, on 2026-12-13. Figures measured 2026-12-12. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The report PDF in this dataset presents the same figures with charts and full tables.

## Files

- `nursing_pay_by_state.csv`: one row per occupation (RN, LPN, CNA, NP) and state
- `nursing_pay_by_specialty_us.csv`: one row per nursing specialty, national
- `report.pdf`: the report, with charts and every table.

## Method

CareJobs.Now open job postings, 2026-12-12: the posted hourly pay of every open job that states one, collected from employers' and agencies' own career sites and feeds, as the site's occupation and state pages show them. A job counts toward a state's pay figures when it states an hourly rate (an annual salary is divided by 2,080 hours; weekly travel packages are excluded here and published in the travel dataset). The 25th percentile, median and 75th percentile are of the distinct posted rates. BLS figures: U.S. Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025 (released 15 May 2026), and BLS Employment Projections 2025-2035 (released 27 Aug 2026).

## Limits

Posted pay is what employers advertise, not what people are paid: it leans toward jobs that publish pay (required by law in CA, CO, IL, MD, NY, WA and other states) and toward hospital and agency postings. A state with few jobs stating pay has a wide margin; use the jobs_stating_hourly_pay column. BLS medians are for May 2025, 19 months earlier than the posting snapshot. Specialty RN jobs are counted under their specialty, not under 'Registered nurse'.

## Where to see the jobs behind the figures

- [Registered nurse jobs and pay by state](https://carejobs.now/occupations/registered-nurse)
- [Highest-paying nursing specialties](https://carejobs.now/highest-paying-nursing-specialties)
- [Healthcare pay report](https://carejobs.now/healthcare-pay-report)
- [Nursing jobs by state](https://carejobs.now/states)

Each CSV row carries a `carejobs_page` (or `source_page`) column with the CareJobs.Now page for that state or occupation.

## Citation

CareJobs.Now (2026). *US Nursing Pay Benchmark by State, 2026-2027: Posted Hourly Pay for RNs, LPNs, CNAs and NPs*. Dataset, version 2026-12-13. https://carejobs.now/occupations/registered-nurse. CC BY 4.0.
