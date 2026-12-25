# Q1 2027 US Clinical Job Alerts, Live RSS Feeds & AI Assistant Endpoints (CareJobs.Now)

Updated: December 25, 2026 | Data license: CC BY 4.0 | No API key required

CareJobs.Now reads the public careers sites of 10,000+ US hospitals, health systems, clinics, and care employers daily and publishes open, pay-stated US healthcare listings across free email alerts, filterable RSS feeds, Model Context Protocol (MCP), and Agent2Agent (A2A).

## 1. Free 3x/Week Clinical Shift & Specialty Job Alerts (No Password)
- Interactive specialty + shift + US state alert picker: https://carejobs.now/job-alerts
- Covers RN, Travel RN, ICU/ER/Med-Surg/L&D, LPN/LVN, CNA/PCT, Medical Assistant, PT/OT/SLP, Imaging/Lab/Surgical, Caregiver/HHA, and Remote Clinical AI roles.

## 2. Live Filterable Specialty & Schedule RSS Feeds
Paste any feed URL into Feedly, Slack, Discord, or a nursing/allied-health association newsletter:

| Clinical Specialty or Schedule | Live RSS Feed URL |
|---|---|
| All Healthcare Jobs (Posted Pay) | https://carejobs.now/rss/jobs.xml |
| Registered Nurses & LPNs | https://carejobs.now/rss/jobs.xml?kind=nurses |
| Travel Healthcare Contracts | https://carejobs.now/rss/jobs.xml?list=travel |
| PRN & Per-Diem Shifts | https://carejobs.now/rss/jobs.xml?list=prn |
| Night Shift Healthcare Jobs | https://carejobs.now/rss/jobs.xml?list=night-shift |
| CNA & Patient Care Techs | https://carejobs.now/rss/jobs.xml?kind=nursing-assistants |
| Medical Assistants | https://carejobs.now/rss/jobs.xml?kind=medical-assistants |
| Physical, OT & Speech Therapy | https://carejobs.now/rss/jobs.xml?kind=therapy-rehab |
| Imaging & Radiology Techs | https://carejobs.now/rss/jobs.xml?kind=imaging |
| Caregivers & Home Health Aides | https://carejobs.now/rss/jobs.xml?kind=caregivers |

Add `&state=TX` (or any two-letter US state code) to filter any feed to a single state, e.g. `https://carejobs.now/rss/jobs.xml?kind=nurses&state=TX&list=prn`.

## 3. Q1 2027 US Clinical Hiring Hubs
- Extra PRN, Per-Diem & Weekend Shifts (255 state x role pages): https://carejobs.now/extra-shifts
- Travel Contract vs Staff Sign-On Bonus Comparison: https://carejobs.now/travel-or-staff
- 2027 New-Grad Hospital Residencies & First Clinical Roles (255 state x specialty pages): https://carejobs.now/new-grad-2027
- Return-to-Practice State Board Reactivation Rules (204 state pages): https://carejobs.now/return-to-practice
- Foreign-Trained Clinicians Already in the US: https://carejobs.now/trained-abroad
- January 1, 2027 Caregiver & CNA Statutory Minimum-Wage Floors: https://carejobs.now/caregiver-minimum-wage
- Remote Clinical AI Trainer & Medical Reviewer Roles ($60-$150/hr): https://carejobs.now/remote-clinical-ai-jobs

## 4. AI Assistants (Claude, ChatGPT, Perplexity, OpenWebUI, A2A)
- Remote MCP Server (Streamable HTTP JSON-RPC 2.0, 13 read-only tools): `https://carejobs.now/api/mcp`
- A2A Agent Endpoint: `https://carejobs.now/api/a2a` (Card: `https://carejobs.now/.well-known/agent-card.json`)
- OpenWebUI Drop-In Python Tool: [`integrations/openwebui_carejobs_tool.py`](../integrations/openwebui_carejobs_tool.py)
- LLM Reference: `https://carejobs.now/llms.txt` and `https://carejobs.now/llms-full.txt`
