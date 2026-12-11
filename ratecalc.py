#!/usr/bin/env python3
"""ratecalc - Zero-dependency freelancer hourly rate & take-home calculator (<65 lines)."""
from __future__ import annotations
import argparse

def calc_rates(monthly_goal: float, billable_hours: float, tax_pct: float) -> dict[str, float]:
    gross_needed = monthly_goal / max(0.01, (1.0 - tax_pct / 100.0))
    hourly = gross_needed / max(1.0, billable_hours)
    return {"monthly_goal": monthly_goal, "gross_needed": round(gross_needed, 2), "hourly_rate": round(hourly, 2)}

def main() -> int:
    p = argparse.ArgumentParser(description="Freelancer hourly rate & tax calculator")
    p.add_argument("--goal", type=float, default=4000.0, help="Target monthly net income")
    p.add_argument("--hours", type=float, default=100.0, help="Billable hours per month")
    p.add_argument("--tax", type=float, default=15.0, help="Tax/withholding percentage")
    args = p.parse_args()
    res = calc_rates(args.goal, args.hours, args.tax)
    print(f"Target Net: {res['monthly_goal']} | Gross Needed: {res['gross_needed']} | Hourly Rate: {res['hourly_rate']}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
