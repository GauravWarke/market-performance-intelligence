"""Unify the fragmented sources into one weekly reporting framework and compute
the KPIs leadership actually steers on. Run:  python src/build_report.py"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def _delta(a: float, b: float) -> str:
    return f"{(b - a) / a * 100:+.1f}%"


def main() -> None:
    web = pd.read_csv(DATA / "web_analytics.csv")
    crm = pd.read_csv(DATA / "crm_leads.csv")
    spend = pd.read_csv(DATA / "campaign_spend.csv")

    df = web.merge(crm, on="week").merge(spend, on="week")          # single source of truth
    df["conversion_rate"] = (df["qualified"] / df["sessions"]).round(4)
    df["cost_per_lead"] = (df["spend_usd"] / df["leads"]).round(2)
    df["lead_quality"] = (df["qualified"] / df["leads"]).round(3)
    df.to_csv(ROOT / "weekly_report.csv", index=False)

    first, last = df.iloc[0], df.iloc[-1]
    print(df[["week", "sessions", "leads", "qualified",
              "conversion_rate", "cost_per_lead"]].tail(8).to_string(index=False))
    print("\n--- Period-over-period (first vs latest week) ---")
    print(f"Conversion rate: {_delta(first.conversion_rate, last.conversion_rate)}")
    print(f"Cost per lead:   {_delta(first.cost_per_lead, last.cost_per_lead)}")
    print(f"Lead quality:    {_delta(first.lead_quality, last.lead_quality)}")
    print(f"\nWrote weekly_report.csv ({len(df)} weeks)")


if __name__ == "__main__":
    main()
