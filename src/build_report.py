"""Unify the fragmented sources into one weekly per-channel reporting framework,
compute ROAS / CAC / CVR, and recommend SCALE vs CUT per channel (AUD).
Run:  python src/build_report.py"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

ROAS_SCALE = 3.0      # >= this -> scale budget
ROAS_CUT = 1.5        # <  this -> cut / rework


def main() -> None:
    ga = pd.read_csv(DATA / "ga4_sessions.csv")
    orders = pd.read_csv(DATA / "orders.csv")
    spend = pd.read_csv(DATA / "ad_spend.csv")

    df = ga.merge(orders, on=["week", "channel"]).merge(spend, on=["week", "channel"])
    df["cvr"] = (df["orders"] / df["sessions"]).round(4)
    df["cac_aud"] = (df["spend_aud"] / df["orders"]).round(2)
    df["roas"] = (df["revenue_aud"] / df["spend_aud"]).round(2)
    df.to_csv(ROOT / "weekly_report.csv", index=False)

    summary = df.groupby("channel").agg(
        sessions=("sessions", "sum"), orders=("orders", "sum"),
        revenue_aud=("revenue_aud", "sum"), spend_aud=("spend_aud", "sum")).reset_index()
    summary["roas"] = (summary["revenue_aud"] / summary["spend_aud"]).round(2)
    summary["cac_aud"] = (summary["spend_aud"] / summary["orders"]).round(2)
    summary["action"] = summary["roas"].apply(
        lambda r: "SCALE" if r >= ROAS_SCALE else ("CUT" if r < ROAS_CUT else "HOLD"))

    print("=== Channel summary (26 weeks, AUD) ===")
    print(summary[["channel", "spend_aud", "revenue_aud", "roas", "cac_aud", "action"]]
          .to_string(index=False))

    best = summary.loc[summary["roas"].idxmax()]
    worst = summary.loc[summary["roas"].idxmin()]
    print("\n=== RECOMMENDATION ===")
    print(f"Scale '{best['channel']}' (ROAS {best['roas']}x, CAC ${best['cac_aud']}). "
          f"Review '{worst['channel']}' (ROAS {worst['roas']}x).")
    print(f"Reallocating ~20% of '{worst['channel']}' spend (~"
          f"${worst['spend_aud'] * 0.2:,.0f}) to '{best['channel']}' could add ~"
          f"${worst['spend_aud'] * 0.2 * (best['roas'] - worst['roas']):,.0f} revenue at current ROAS.")
    print("\nWrote weekly_report.csv")


if __name__ == "__main__":
    main()
