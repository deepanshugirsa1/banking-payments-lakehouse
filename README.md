# Banking Payments & Risk Data Lakehouse on AWS

AWS lakehouse (S3, Glue, EMR, Redshift) reconciling daily payment and lending transactions into a SOX-compliant source-of-truth warehouse.

> **Status: ~60% complete.** PySpark-style ETL, dbt marts, Great Expectations checks, and Terraform stubs run locally on DuckDB. Full AWS deployment and CloudWatch monitoring are planned.

## Quickstart

```bash
pip install -r requirements.txt
python data/generate_transactions.py
python spark/etl_payments.py
dbt build --profiles-dir .
python quality/run_checks.py
```

See [docs/ROADMAP.md](docs/ROADMAP.md).
