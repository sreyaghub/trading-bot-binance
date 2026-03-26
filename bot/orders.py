from bot.client import get_client

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        quantity = float(quantity)

        if order_type == "MARKET":
            order = client.create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"
            )

        else:
            raise Exception("Invalid order type")

        return order

    except Exception as e:
        return {"error": str(e)}