# balance_observer.py

class IBalanceObserver:
    def update(self, balance, transaction):
        """Handle balance updates."""
        raise NotImplementedError("Subclasses must implement update method.")


class PrintObserver(IBalanceObserver):
    def update(self, balance, transaction):
        """Print balance update message."""
        print(
            f"Balance updated: {balance} "
            f"(transaction: {transaction.category}, "
            f"amount: {transaction.amount})"
        )


class LowBalanceAlertObserver(IBalanceObserver):
    def __init__(self, threshold=100):
        self.threshold = threshold
        self.alert_triggered = False

    def update(self, balance, transaction):
        """Alert if balance drops below threshold."""
        self.alert_triggered = balance < self.threshold
        if self.alert_triggered:
            print(
                f"Low balance alert: {balance} is below the threshold "
                f"of {self.threshold}."
            )
