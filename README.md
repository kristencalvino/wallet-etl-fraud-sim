# Wallet ETL & Fraud Anomaly Simulation (Mini Project)

Self-initiated simulation of data-quality checks, a basic ETL script, incident runbook,
and initial fraud triage rules on a synthetic e-wallet transaction dataset.

> **Disclaimer:** Uses dummy/synthetic data (`data/transactions_dummy.csv`). Not a production
> pipeline or official company work.

## What This Covers
- **Data Quality & ETL (`src/etl_pipeline.py`):** Extracts CSV transactions, isolates missing
  required fields and duplicate `tx_id` rows into rejected outputs, and writes logs.
- **SQL Anomaly Queries (`src/anomaly_checks.sql`):** Checks duplicates, nulls, high-value
  transactions, repeated failures, and multi-device/location shifts.
- **Incident Runbook (`runbook.md`):** Triage steps, escalation criteria, and post-incident note format.
- **Fraud Triage Notes (`docs/fraud_triage_summary.md`):** Priority grouping (`P1`/`P3`) and mitigation ideas.

## How to Run (Local / Colab)
```bash
pip install -r requirements.txt
python src/etl_pipeline.py
