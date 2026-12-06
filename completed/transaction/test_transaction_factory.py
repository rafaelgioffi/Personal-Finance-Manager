import unittest

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_factory import TransactionFactory


class TestTransactionFactory(unittest.TestCase):
    def test_create_returns_transaction_for_category(self):
        transaction = TransactionFactory.create(
            75, TransactionCategory.EXPENSE
        )
        self.assertEqual(
            transaction,
            Transaction(
                75,
                TransactionCategory.EXPENSE,
            ),
        )

    def test_create_rejects_unsupported_category(self):
        with self.assertRaises(ValueError):
            TransactionFactory.create(75, "expense")


if __name__ == "__main__":
    unittest.main()
