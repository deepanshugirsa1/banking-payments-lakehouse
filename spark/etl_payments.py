"""Local ETL simulating PySpark bronze→silver transform."""
import pandas as pd
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw" / "payments_raw.csv"
SILVER = Path(__file__).resolve().parents[1] / "data" / "silver"
SILVER.mkdir(parents=True, exist_ok=True)

def main():
    df = pd.read_csv(RAW)
    df = df[df["amount"] > 0].drop_duplicates("txn_id")
    df["reconciled"] = df["status"] == "settled"
    out = SILVER / "payments_silver.parquet"
    df.to_parquet(out, index=False)
    print(f"Silver layer: {len(df)} rows -> {out}")

if __name__ == "__main__":
    main()
