# Legacy Shop

Synthetic Python 3 order processing code for a small mail-order shop.
Prices are whole currency units. The caller owns the inventory and sale journal.
No external packages or services are required.

Run this example from the repository root.

```python
from shop.orders import checkout

inventory = {"A": 4}
journal = []
lines = [{"sku": "A", "qty": 2, "price": 28}]
print(checkout(lines, inventory, journal, "SAVE10"))
print(inventory, journal)
```
