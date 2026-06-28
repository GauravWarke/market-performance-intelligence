"""Scenario: Driftwood — a Melbourne D2C homewares brand running paid media on
Google & Meta. Three *fragmented* weekly sources (the real pain: no single
source of truth) split by channel. All figures in AUD."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHANNELS = ["Google Ads", "Meta Ads"]


def main(weeks: int = 26, seed: int = 7) -> None:
    rng = np.random.default_rng(seed)
    DATA.mkdir(parents=True, exist_ok=True)
    wk = pd.date_range("2025-07-07", periods=weeks, freq="W-MON").strftime("%Y-%m-%d")

    ga, orders, spend = [], [], []
    # Google converts better/cheaper; Meta drives volume but weaker ROAS
    profile = {"Google Ads": dict(sess=(3000, 6000), cvr=(.020, .035), aov=(80, 140), cpc=(1.1, 2.0)),
               "Meta Ads":   dict(sess=(5000, 9000), cvr=(.008, .018), aov=(60, 110), cpc=(0.6, 1.2))}
    for ch in CHANNELS:
        p = profile[ch]
        for i, w in enumerate(wk):
            sessions = int(rng.integers(*p["sess"]) + i * 40)
            cvr = rng.uniform(*p["cvr"])
            n_orders = max(1, int(sessions * cvr))
            aov = rng.uniform(*p["aov"])
            revenue = round(n_orders * aov, 2)
            cpc = rng.uniform(*p["cpc"])
            ad_spend = round(sessions * cpc, 2)
            ga.append((w, ch, sessions))
            orders.append((w, ch, n_orders, revenue))
            spend.append((w, ch, ad_spend))

    pd.DataFrame(ga, columns=["week", "channel", "sessions"]).to_csv(
        DATA / "ga4_sessions.csv", index=False)
    pd.DataFrame(orders, columns=["week", "channel", "orders", "revenue_aud"]).to_csv(
        DATA / "orders.csv", index=False)
    pd.DataFrame(spend, columns=["week", "channel", "spend_aud"]).to_csv(
        DATA / "ad_spend.csv", index=False)
    print(f"Generated 3 fragmented sources x {weeks} weeks x {len(CHANNELS)} channels -> {DATA}")


if __name__ == "__main__":
    main()
