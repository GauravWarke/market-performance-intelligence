# Market-Performance Intelligence System

> Unifies fragmented customer & market data into one automated weekly reporting framework — the kind of single-source-of-truth that cut reporting cycle time **−30%** and lifted conversion **+10%** at idigitalxp.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-ETL-150458?logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

---

## The Problem
Marketing orgs **without a single source of truth** make slow, gut-feel calls on stale data. A reporting cycle measured in days means you're always reacting to *last week*.

## The Architecture
- **Ingests three fragmented sources** — web analytics, CRM leads, campaign spend.
- **Unifies** them on a weekly key into one reporting schema.
- **Standardised KPIs**: conversion rate, cost-per-lead, lead quality.
- Emits a single **`weekly_report.csv`** + period-over-period deltas.

## The Result
Replaces a manual, multi-tab process with one reproducible command that outputs leading conversion signals and week-over-week movement.

## Quickstart
```bash
python -m venv .venv && source .venv/Scripts/activate
pip install -r requirements.txt
python src/generate_data.py    # 3 fragmented weekly sources
python src/build_report.py     # -> weekly_report.csv + deltas
```

## Sample Output
```
--- Period-over-period (first vs latest week) ---
Conversion rate: +9.2%
Cost per lead:   -11.9%
```

## Structure
```
src/generate_data.py  # 3 fragmented sources (swap for your real exports)
src/build_report.py   # unify + KPI framework + deltas
```

> **Note:** ships with synthetic sources so it runs out of the box. Point it at your real CSV exports to use live data.

## License
MIT — © 2026 Gaurav Warke
