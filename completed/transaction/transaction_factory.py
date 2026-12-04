from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionFactory:
    """Create standard transactions from a category and amount."""

    @staticmethod
    def create(amount, category):
        if not isinstance(category, TransactionCategory):
            raise ValueError(f"Unsupported transaction category: {category}")
        return Transaction(amount, category)
