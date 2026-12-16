
from cash_register import CashRegister

# Create a cash register with a 20% discount
register = CashRegister(20)

# Add items
register.add_item("Milk", 60, 2)
register.add_item("Bread", 50, 1)

# Display the register information
print("Items:", register.items)
print("Total before discount:", register.total)

# Apply discount
register.apply_discount()
print("Total after discount:", register.total)

# Void the last transaction
register.void_last_transaction()
print("Items after void:", register.items)
print("Total after void:", register.total)
