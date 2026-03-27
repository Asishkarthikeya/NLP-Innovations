"""Shopping cart with common bugs for DiffMaster live webhook test."""

cart = []

def add_item(name, price, quantity):
    item = {"name": name, "price": price, "qty": quantity}
    cart.append(item)

def get_total():
    total = 0
    for item in cart:
        total += item["price"] * item["quantity"]  # Bug: key is "qty" not "quantity"
    return total

def apply_discount(percent):
    discount = percent / 100
    for item in cart:
        item["price"] = item["price"] - (item["price"] * discount)
    # Bug: calling apply_discount twice will double-discount

def remove_item(name):
    for item in cart:
        if item["name"] == name:
            cart.remove(item)  # Bug: modifying list while iterating

def get_most_expensive():
    return max(cart, key=lambda x: x["cost"])  # Bug: key is "price" not "cost"

def checkout(payment):
    total = get_total()
    if payment > total:  # Bug: should be >= 
        change = payment - total
        cart = []  # Bug: UnboundLocalError, shadows global
        return change
    return -1
