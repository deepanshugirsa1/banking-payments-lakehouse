import pandas as pd
from pathlib import Path
import random

OUT = Path(__file__).parent / "raw"
OUT.mkdir(parents=True, exist_ok=True)
rows = [{
    "txn_id": f"t{i}", "account_id": f"a{random.randint(1,20)}",
    "amount": round(random.uniform(10, 5000), 2),
    "txn_type": random.choice(["payment", "lending", "refund"]),
    "status": random.choice(["settled", "pending", "failed"]),
} for i in range(1000)]
pd.DataFrame(rows).to_csv(OUT / "payments_raw.csv", index=False)
print(f"Wrote {len(rows)} transactions")
