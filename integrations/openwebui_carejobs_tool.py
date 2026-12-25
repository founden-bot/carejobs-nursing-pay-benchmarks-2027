"""
title: CareJobs.Now US Healthcare Jobs, Q1 2027 Pay & Shift Alerts
author: CareJobs.Now
author_url: https://carejobs.now
funding_url: https://carejobs.now/data
version: 1.2.0
license: MIT
description: Query live US hospital, travel nurse, PRN/extra-shift, CNA, LPN, MA, and allied-health jobs, posted hourly pay, FY2027 GSA travel stipends, and Q1 2027 clinical hiring hubs directly from CareJobs.Now MCP (free, no API key).
"""

import json
import urllib.request
from typing import Optional

MCP_URL = "https://carejobs.now/api/mcp"


def _mcp_call(tool_name: str, arguments: dict) -> str:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "OpenWebUI-CareJobs-Tool/1.2.0",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    content = data.get("result", {}).get("content", [])
    return "\n".join(c.get("text", "") for c in content if isinstance(c, dict) and c.get("text"))


class Tools:
    def search_us_healthcare_jobs(
        self,
        query: Optional[str] = None,
        kind: Optional[str] = None,
        state: Optional[str] = None,
        min_hourly_usd: Optional[int] = None,
        remote: Optional[bool] = None,
        limit: int = 10,
    ) -> str:
        """
        Search live open US healthcare jobs (RNs, travel nurses, CNAs, LPNs, MAs, therapists, imaging/lab techs, caregivers, remote clinical AI) with posted pay and direct CareJobs.Now apply links.
        """
        args = {"limit": max(1, min(25, int(limit)))}
        if query:
            args["query"] = query
        if kind:
            args["kind"] = kind
        if state:
            args["state"] = state
        if min_hourly_usd is not None:
            args["min_hourly_usd"] = int(min_hourly_usd)
        if remote is not None:
            args["remote"] = bool(remote)
        return _mcp_call("search_healthcare_jobs", args)

    def get_q1_2027_clinical_lanes(
        self,
        lane: str = "all",
        role: Optional[str] = None,
        state: Optional[str] = None,
    ) -> str:
        """
        Get direct CareJobs.Now Q1 2027 clinical hiring hubs: PRN/per-diem extra shifts, travel contract vs staff sign-on bonuses, 2027 new-grad residencies, return-to-practice board rules, foreign-trained US clinicians, Jan 1 2027 minimum-wage floors, and free 3x/week shift job alerts.
        """
        args = {"lane": lane}
        if role:
            args["role"] = role
        if state:
            args["state"] = state
        return _mcp_call("get_q1_2027_clinical_lanes", args)

    def calculate_travel_nurse_gsa_blended_rate(
        self,
        specialty: str = "icu-travel-rn",
        state: Optional[str] = None,
        metro: Optional[str] = None,
        contract_hours: int = 36,
        month: str = "January",
    ) -> str:
        """
        Calculate FY2027 federal GSA tax-free weekly housing and meal stipends, 36hr vs 48hr blended hourly rate, and W-2 staff equivalent for travel nurses and allied clinicians.
        """
        args = {"specialty": specialty, "contract_hours": 48 if contract_hours == 48 else 36, "month": month}
        if state:
            args["state"] = state
        if metro:
            args["metro"] = metro
        return _mcp_call("calculate_gsa_blended_rate", args)
