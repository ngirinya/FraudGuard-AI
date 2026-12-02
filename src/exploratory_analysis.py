import pandas as pd


def analyse_transactions(transactions):
    analysis = {
        "total_transactions": len(transactions),
        "total_amount": transactions["amount"].sum(),
        "average_amount": transactions["amount"].mean(),
        "median_amount": transactions["amount"].median(),
        "highest_amount": transactions["amount"].max(),
        "lowest_amount": transactions["amount"].min(),
        "transactions_by_location": transactions["location"].value_counts(),
        "transactions_by_customer": transactions["customer_id"].value_counts(),
        "transactions_by_payment_method": transactions["payment_method"].value_counts()
    }

    return analysis