"""Generate three *fragmented* weekly sources (the real-world pain: no single
source of truth) so the report builder has something to unify."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def main(weeks: int = 26, seed: int = 7) -> None:
    rng = np.random.default_rng(seed)
    DATA.mkdir(parents=True, exist_ok=True)
    wk = pd.date_range("2025-07-07", periods=weeks, freq="W-MON").strftime("%Y-%m-%d")

    sessions = rng.integers(8000, 15000, weeks) + np.arange(weeks) * 120
    pd.DataFrame({"week": wk, "sessions": sessions,
                  "bounce_rate": np.round(rng.uniform(.35, .6, weeks), 3)}
                 ).to_csv(DATA / "web_analytics.csv", index=False)

    leads = (sessions * rng.uniform(.03, .06, weeks)).astype(int)
    qualified = (leads * rng.uniform(.4, .7, weeks)).astype(int)
    pd.DataFrame({"week": wk, "leads": leads, "qualified": qualified}
                 ).to_csv(DATA / "crm_leads.csv", index=False)

    pd.DataFrame({"week": wk, "spend_usd": np.round(rng.uniform(4000, 9000, weeks), 2)}
                 ).to_csv(DATA / "campaign_spend.csv", index=False)

    print(f"Generated 3 fragmented sources x {weeks} weeks -> {DATA}")


if __name__ == "__main__":
    main()
