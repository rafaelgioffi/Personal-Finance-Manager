import unittest
from contextlib import redirect_stdout
from io import StringIO

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver, PrintObserver


class TestLowBalanceAlertObserver(unittest.TestCase):

    def setUp(self):
        self.balance = Balance.get_instance()
        self.balance.reset()
        self.observers = []

    def tearDown(self):
        for observer in self.observers:
            self.balance.unregister_observer(observer)

    def test_alert_triggers_on_low_balance(self):
        observer = LowBalanceAlertObserver(threshold=50)
        self.observers.append(observer)
        self.balance.register_observer(observer)

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME)
        )
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE)
        )
        self.assertTrue(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME)
        )
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE)
        )
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE)
        )
        self.assertTrue(observer.alert_triggered)

    def test_print_observer_reports_balance_change(self):
        observer = PrintObserver()
        self.observers.append(observer)
        self.balance.register_observer(observer)
        output = StringIO()

        with redirect_stdout(output):
            self.balance.apply_transaction(
                Transaction(25, TransactionCategory.INCOME)
            )

        self.assertIn("Balance updated: 25.0", output.getvalue())


if __name__ == "__main__":
    unittest.main()
