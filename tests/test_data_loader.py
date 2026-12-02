import unittest
from src.data_loader import load_transactions


class TestDataLoader(unittest.TestCase):

    def test_load_transactions(self):
        transactions = load_transactions("data/raw/transactions.csv")

        self.assertEqual(len(transactions), 5)
        self.assertIn("transaction_id", transactions.columns)
        self.assertIn("amount", transactions.columns)


if __name__ == "__main__":
    unittest.main()