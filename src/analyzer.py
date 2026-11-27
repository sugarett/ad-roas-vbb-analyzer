from dataclasses import dataclass
from typing import List
import pandas as pd
import numpy as np


@dataclass
class CampaignPerformance:
    campaign_id: str
    channel: str
    total_spend: float
    reported_revenue: float
    crm_verified_revenue: float
    true_roas: float
    cpa: float
    is_anomaly: bool


class VBBAnalyzer:
    """Evaluates ad campaign efficiency by reconciling ad platform data with CRM revenue."""

    def __init__(self, roas_threshold: float = 1.5, cpa_zscore_limit: float = 2.0):
        self.roas_threshold = roas_threshold
        self.cpa_zscore_limit = cpa_zscore_limit

    def reconcile_performance(
        self, ad_df: pd.DataFrame, crm_df: pd.DataFrame
    ) -> List[CampaignPerformance]:
        """
        Merges ad spend metrics with CRM closed-won deals on campaign_id
        and computes verified ROAS and CPA anomaly flags.
        """
        if ad_df.empty:
            return []

        crm_agg = (
            crm_df.groupby("campaign_id", as_index=False)["closed_revenue"].sum()
            if not crm_df.empty
            else pd.DataFrame(columns=["campaign_id", "closed_revenue"])
        )

        merged = pd.merge(ad_df, crm_agg, on="campaign_id", how="left")
        merged["closed_revenue"] = merged["closed_revenue"].fillna(0.0)

        merged["cpa"] = np.where(
            merged["conversions"] > 0,
            merged["spend"] / merged["conversions"],
            np.nan,
        )
        cpa_mean = merged["cpa"].mean()
        cpa_std = merged["cpa"].std(ddof=0)

        results: List[CampaignPerformance] = []
        for _, row in merged.iterrows():
            spend = float(row["spend"])
            crm_rev = float(row["closed_revenue"])
            true_roas = round(crm_rev / spend, 4) if spend > 0 else 0.0
            cpa_val = float(row["cpa"]) if pd.notna(row["cpa"]) else 0.0

            is_anomaly = False
            if cpa_std and cpa_std > 0 and pd.notna(row["cpa"]):
                z_score = (cpa_val - cpa_mean) / cpa_std
                if z_score > self.cpa_zscore_limit:
                    is_anomaly = True

            results.append(
                CampaignPerformance(
                    campaign_id=str(row["campaign_id"]),
                    channel=str(row.get("channel", "unknown")),
                    total_spend=spend,
                    reported_revenue=float(row.get("reported_revenue", 0.0)),
                    crm_verified_revenue=crm_rev,
                    true_roas=true_roas,
                    cpa=round(cpa_val, 2),
                    is_anomaly=is_anomaly,
                )
            )

        return results
