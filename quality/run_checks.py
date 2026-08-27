import pandas as pd
from pathlib import Path

SILVER = Path(__file__).resolve().parents[1] / "data" / "silver" / "payments_silver.parquet"

def main():
    df = pd.read_parquet(SILVER)
    assert df["txn_id"].is_unique, "Duplicate txn_id"
    assert (df["amount"] > 0).all(), "Non-positive amounts"
    recon_rate = df["reconciled"].mean()
    print(f"Checks passed. Reconciliation rate: {recon_rate:.1%}")

if __name__ == "__main__":
    main()
