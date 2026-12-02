import unittest
from src.transaction import create_transaction


class TestTransaction(unittest.TestCase):

    def test_create_valid_transaction(self):
        transaction = create_transaction(
            "TX001",
            "CUST001",
            500000,
            "Lagos",
            "14:30",
            "Debit Card"
        )

        self.assertEqual(transaction["transaction_id"], "TX001")
        self.assertEqual(transaction["amount"], 500000)

    def test_reject_negative_amount(self):
        with self.assertRaises(ValueError):
            create_transaction(
                "TX002",
                "CUST001",
                -100,
                "Lagos",
                "14:30",
                "Debit Card"
            )


if __name__ == "__main__":
    unittest.main()
