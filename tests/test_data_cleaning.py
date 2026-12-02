import unittest
import pandas as pd
from src.data_cleaning import clean_transactions


class TestDataCleaning(unittest.TestCase):

    def test_remove_invalid_amounts(self):
        transactions = pd.DataFrame({
            "transaction_id": ["TX001", "TX002"],
            "customer_id": ["CUST001", "CUST002"],
            "amount": [5000, -100],
            "location": ["Lagos", "Abuja"],
            "transaction_time": ["08:30", "09:15"],
            "payment_method": ["Debit Card", "Bank Transfer"]
        })

        cleaned = clean_transactions(transactions)

        self.assertEqual(len(cleaned), 1)
        self.assertEqual(cleaned.iloc[0]["amount"], 5000)


if __name__ == "__main__":
    unittest.main()