def cart_total(price, quantity):
    if not isinstance(price, (int, float)) or price < 0:
        raise ValueError("Price must be non-negative number")
    if not isinstance(quantity, int) or quantity <= 0:
        raise ValueError("Quantity must be positive integer")
