SELECT
    txn_id,
    account_id,
    amount,
    txn_type,
    status,
    reconciled,
    CASE WHEN status = 'settled' THEN amount ELSE 0 END AS settled_amount
FROM {{ ref('stg_payments') }}
