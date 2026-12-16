
class CashRegister:
    # Initialize the cash register
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # Get the discount
    @property
    def discount(self):
        return self._discount

    # Validate the discount
    @discount.setter
    def discount(self, value):
        if type(value) is int and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")
            self._discount = 0

    # Add an item to the cash register
    def add_item(self, item, price, quantity=1):
        self.total += price * quantity

        # Add the item according to its quantity
        self.items.extend([item] * quantity)

        # Record the transaction
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }

        self.previous_transactions.append(transaction)

    # Apply a discount to the total
    def apply_discount(self):
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total -= self.total * (self.discount / 100)

        print(f"After the discount, the total comes to ${self.total:g}.")

    # Remove the last transaction
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        # Get and remove the last transaction
        transaction = self.previous_transactions.pop()

        # Subtract the entire transaction from the total
        self.total -= transaction["price"] * transaction["quantity"]

        # Remove all copies of that item
        for _ in range(transaction["quantity"]):
            self.items.remove(transaction["item"])

        # Avoid small floating-point calculation errors
        self.total = round(self.total, 2)
