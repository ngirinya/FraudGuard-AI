import matplotlib.pyplot as plt


def plot_transaction_amounts(transactions):
    plt.figure(figsize=(10, 5))

    plt.bar(
        transactions["transaction_id"],
        transactions["amount"]
    )

    plt.title("Transaction Amounts")
    plt.xlabel("Transaction ID")
    plt.ylabel("Amount (NGN)")

    plt.tight_layout()
    plt.savefig("reports/transaction_amounts.png")
    plt.close()


def plot_transactions_by_location(transactions):
    location_counts = transactions["location"].value_counts()

    plt.figure(figsize=(8, 5))

    plt.bar(
        location_counts.index,
        location_counts.values
    )

    plt.title("Transactions by Location")
    plt.xlabel("Location")
    plt.ylabel("Number of Transactions")

    plt.tight_layout()
    plt.savefig("reports/transactions_by_location.png")
    plt.close()