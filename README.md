# Personal Finance Manager

A small command-line example of a personal finance manager built with design
patterns.

## Patterns

- **Singleton — `Balance`:** one shared balance manager is returned by
  `Balance.get_instance()`. This keeps transactions applied to the same balance.
- **Adapter — `TransactionAdapter`:** converts an external freelance income
  into the application's `Transaction` format. The invoice and project details
  stay with the external record; the manager only needs its amount and income
  category.
- **Observer — balance observers:** `Balance` notifies registered observers
  after each applied transaction. `LowBalanceAlertObserver` tracks whether the
  balance is below its threshold, and `PrintObserver` reports each change.
- **Factory — `TransactionFactory`:** centralizes creation of standard
  transactions and rejects categories outside the enum. It gives the
  application one place to extend transaction creation rules.

The Factory was chosen because transactions are created both directly by the
application and from external sources through the Adapter. Keeping standard
creation in one place makes category validation consistent and the creation
rules easier to test. The trade-off is an extra class for a currently small
number of transaction types.

## Run

From this directory, run:

```text
python main.py
```

Run the unit tests with:

```text
python -m unittest discover -s . -p "test_*.py"
```

## Reflection

Singleton keeps a single balance across the application, at the cost of shared
state that tests must reset. Adapter lets external freelance income use the
same transaction flow without coupling the balance manager to platform data.
Observer separates balance updates from alerts and console output, though
observers need to be registered and cleaned up when their lifetime ends.
Factory centralizes standard transaction creation, adding a small layer that
is useful if creation rules grow but is extra structure for this example.
