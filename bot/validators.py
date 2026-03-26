def validate_input(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValueError("Symbol required")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Invalid order type")

    try:
        quantity = float(quantity)
        if quantity <= 0:
            raise ValueError
    except:
        raise ValueError("Invalid quantity")

    if order_type == "LIMIT":
        if not price:
            raise ValueError("Price required for LIMIT order")