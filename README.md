# Ad-ROAS & Value-Based Bidding (VBB) Analyzer

An automated RevOps and ad-tech data pipeline designed to ingest Google/Meta advertising campaign exports alongside CRM conversion logs (HubSpot/Salesforce). It calculates customer Lifetime Value (LTV) scores for Value-Based Bidding (VBB) optimization and detects CPA/ROAS anomalies across channels.

## Architecture & Core Features
- **Multi-Channel Ingestion**: Normalizes ad spend, clicks, and conversion exports from Google Ads and Meta Ads.
- **CRM Attribution & LTV Scoring**: Joins hashed user/click identifiers (`gclid`, `fbclid`, or `lead_id`) with CRM closed-won revenue to compute actual ROAS vs. platform-reported ROAS.
- **Anomaly Detection**: Flags statistically significant CPA spikes and conversion tracking drop-offs.

## Upcoming Development Roadmap
- [ ] Add automated schema validation using Pydantic for CSV and webhook payloads.
- [ ] Implement Z-score and rolling-window anomaly detection for daily CPA/ROAS metrics.
- [ ] Build FastAPI endpoints for real-time CRM webhook ingestion.
- [ ] Expand unit test coverage for edge cases (missing attribution IDs, currency conversion, delayed conversions).
