"""This module serves as the entry point for the program."""
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver
from balance.balance_observer import PrintObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_adapter import TransactionAdapter
from transaction.external_income_transaction import ExternalFreelanceIncome
from transaction.transaction_factory import TransactionFactory


def main():
    print("Adding transactions...")
    balance = Balance.get_instance()
    balance.reset()
    balance.register_observer(LowBalanceAlertObserver(threshold=100))
    balance.register_observer(PrintObserver())

    # Create standard transactions
    transactions = [
        TransactionFactory.create(100, TransactionCategory.INCOME),
        TransactionFactory.create(50, TransactionCategory.EXPENSE),
        TransactionFactory.create(200, TransactionCategory.INCOME),
        TransactionFactory.create(75, TransactionCategory.EXPENSE),
    ]

    # Create an external income transaction (via Adapter pattern)
    freelance_income = ExternalFreelanceIncome(1200, "INV-98765", "Mobile App Project")
    adapter = TransactionAdapter(freelance_income)
    adapted_transaction = adapter.to_transaction()

    all_transactions = transactions + [adapted_transaction]

    for transaction in all_transactions:
        balance.apply_transaction(transaction)

    balance.summary()

if __name__ == "__main__":
    main()
