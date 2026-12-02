import pandas as pd
def clean_transactions(transactions):
    transactions = transactions.copy()

    transactions["transaction_id"] = (
        transactions["transaction_id"].str.strip()
    )

    transactions["customer_id"] = (
        transactions["customer_id"].str.strip()
    )

    transactions["location"] = (
        transactions["location"].str.strip().str.title()
    )

    transactions["payment_method"] = (
        transactions["payment_method"].str.strip().str.title()
    )

    transactions["amount"] = pd.to_numeric(
        transactions["amount"],
        errors="coerce"
    )

    transactions = transactions.dropna()

    transactions = transactions.drop_duplicates(
        subset=["transaction_id"]
    )

    transactions = transactions[
        transactions["amount"] > 0
    ]

    return transactions