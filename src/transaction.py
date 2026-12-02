def create_transaction(
    transaction_id,
    customer_id,
    amount,
    location,
    transaction_time,
    payment_method
):
    if not isinstance(transaction_id, str) or not transaction_id.strip():
        raise ValueError("Transaction ID must be a non-empty string.")

    if not isinstance(customer_id, str) or not customer_id.strip():
        raise ValueError("Customer ID must be a non-empty string.")

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError("Transaction amount must be a number.")

    if amount <= 0:
        raise ValueError("Transaction amount must be greater than zero.")

    if not isinstance(location, str) or not location.strip():
        raise ValueError("Location must be a non-empty string.")

    if not isinstance(transaction_time, str) or not transaction_time.strip():
        raise ValueError("Transaction time must be a non-empty string.")

    if not isinstance(payment_method, str) or not payment_method.strip():
        raise ValueError("Payment method must be a non-empty string.")

    transaction = {
        "transaction_id": transaction_id,
        "customer_id": customer_id,
        "amount": amount,
        "location": location,
        "transaction_time": transaction_time,
        "payment_method": payment_method
    }

    return transaction
