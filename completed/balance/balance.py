from transaction.transaction_category import TransactionCategory


class Balance:
    """Singleton to track the balance."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize the shared balance once."""
        if getattr(self, "_initialized", False):
            return
        self.balance = 0.0
        self._observers = []
        self._initialized = True

    @classmethod
    def get_instance(cls):
        """Return the shared Balance instance."""
        return cls()

    def reset(self):
        """Reset the net balance to zero."""
        self.balance = 0.0

    def add_income(self, amount):
        """Add income to the balance."""
        self.balance += amount

    def add_expense(self, amount):
        """Subtract expense from the balance."""
        self.balance -= amount

    def apply_transaction(self, transaction):
        """
        Apply a Transaction object to update the balance.

        Args:
            transaction (Transaction): The transaction to apply.
        """
        if transaction.category == TransactionCategory.INCOME:
            self.add_income(transaction.amount)
        elif transaction.category == TransactionCategory.EXPENSE:
            self.add_expense(transaction.amount)
        else:
            raise ValueError(
                f"Unsupported transaction category: {transaction.category}"
            )
        self._notify_observers(transaction)

    def register_observer(self, observer):
        """Register an observer to receive balance updates."""
        if not callable(getattr(observer, "update", None)):
            raise TypeError("Observer must provide an update method.")
        if observer not in self._observers:
            self._observers.append(observer)

    def unregister_observer(self, observer):
        """Remove a previously registered observer."""
        self._observers.remove(observer)

    def _notify_observers(self, transaction):
        for observer in tuple(self._observers):
            observer.update(self.balance, transaction)

    def get_balance(self):
        """Get the current net balance."""
        print(f"Current balance: {self.balance}")
        return self.balance

    def summary(self):
        """Return a summary string of the net balance."""
        print(f"Net balance: {self.balance}")
        return f"Net balance: {self.balance}"
