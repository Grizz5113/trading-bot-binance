def validate_order(order_type, price, quantity):
    if order_type.upper() == "LIMIT" and price is None:
        raise ValueError("LIMIT order requires price")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    if order_type.upper() == "MARKET" and price is not None:
        raise ValueError("MARKET order should not have price")