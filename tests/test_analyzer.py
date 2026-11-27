import pandas as pd
from src.analyzer import VBBAnalyzer


def test_reconcile_performance_calculates_true_roas():
    ad_data = pd.DataFrame(
        [
            {
                "campaign_id": "camp_001",
                "channel": "google_search",
                "spend": 1000.0,
                "conversions": 10,
                "reported_revenue": 2500.0,
            },
            {
                "campaign_id": "camp_002",
                "channel": "meta_paid",
                "spend": 500.0,
                "conversions": 5,
                "reported_revenue": 800.0,
            },
        ]
    )

    crm_data = pd.DataFrame(
        [
            {"campaign_id": "camp_001", "closed_revenue": 3200.0},
            {"campaign_id": "camp_002", "closed_revenue": 400.0},
        ]
    )

    analyzer = VBBAnalyzer()
    results = analyzer.reconcile_performance(ad_data, crm_data)

    assert len(results) == 2
    assert results[0].true_roas == 3.2
    assert results[1].true_roas == 0.8
