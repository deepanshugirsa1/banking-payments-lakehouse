SELECT
    txn_id,
    account_id,
    amount,
    txn_type,
    status,
    reconciled
FROM read_parquet('../data/silver/payments_silver.parquet')
