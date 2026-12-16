
class CashRegister:
    # Initialize the cash register
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []
        self._discount_applied = False

    # Get the discount value
    @property
    def discount(self):
        return self._discount

    # Validate the discount
    @discount.setter
    def discount(self, value):
        if type(value) == int and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")
            self._discount = 0

    # Recalculate the total
    def calculate_total(self):
        subtotal = sum(
            transaction["price"] * transaction["quantity"]
            for transaction in self.previous_transactions
        )

        if self._discount_applied:
            self.total = subtotal * (1 - self.discount / 100)
        else:
            self.total = subtotal

    # Add an item to the cash register
    def add_item(self, item, price, quantity=1):
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }

        self.items.extend([item] * quantity)
        self.previous_transactions.append(transaction)

        self.calculate_total()

    # Apply a discount to the total
    def apply_discount(self):
        if not self.previous_transactions or not self.discount:
            print("There is no discount to apply.")
            return

        self._discount_applied = True
        self.calculate_total()
        print(f"After the discount, the total comes to ${self.total:g}.")

    # Void the last transaction
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()
        del self.items[-transaction["quantity"]:]

        self.calculate_total()
