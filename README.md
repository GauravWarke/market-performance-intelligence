# Market-Performance Intelligence System

> **Scenario — Driftwood (Melbourne D2C homewares brand).**
> Unifies GA4 + orders + ad spend into one weekly **per-channel** view (Google vs Meta), computes ROAS / CAC / CVR in **AUD**, and recommends **SCALE vs CUT** with a budget-reallocation impact estimate.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-ETL-150458?logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

---

## The Problem
Driftwood's marketing data lives in three places (analytics, store/CRM, ad platforms). Without a single weekly source of truth, budget decisions are gut-feel and conversion opportunities leak.

## The Architecture
- **Ingests three fragmented sources** split by channel: GA4 sessions, orders/revenue, ad spend.
- **Unifies** on `week × channel` into one reporting schema.
- **KPIs**: conversion rate, CAC, ROAS, AOV.
- **Decision rule**: ROAS ≥ 3.0 → SCALE, < 1.5 → CUT, else HOLD — plus a budget-reallocation revenue estimate.

## The Result (sample run, synthetic AU data)
```
=== Channel summary (26 weeks, AUD) ===
   channel  spend_aud  revenue_aud  roas  cac_aud action
Google Ads  202070.13    408471.59  2.02    54.97   HOLD
  Meta Ads  181600.95    225830.00  1.24    67.84    CUT
Reallocating ~20% of 'Meta Ads' spend (~$36,320) to 'Google Ads' could add ~$28,330 revenue.
```

## Quickstart
```bash
python -m venv .venv && source .venv/Scripts/activate
pip install -r requirements.txt
python src/generate_data.py    # 3 fragmented weekly sources x 2 channels
python src/build_report.py     # -> weekly_report.csv + channel decisions
```

## Structure
```
src/generate_data.py  # GA4 / orders / ad-spend sources (swap for your real exports)
src/build_report.py   # unify + KPI framework + SCALE/CUT recommendation
```

> Ships with synthetic sources so it runs out of the box. Point it at your real GA4 / Shopify / ad-platform exports for live data.

## License
MIT — © 2026 Gaurav Warke
