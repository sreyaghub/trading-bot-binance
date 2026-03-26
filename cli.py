import argparse
import logging

from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logger

setup_logger()

def main():
    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)

    args = parser.parse_args()

    try:
        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

        logging.info(f"Request: {vars(args)}")

        response = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        if "error" in response:
            print("\n❌ ORDER FAILED:", response["error"])
            logging.error(response["error"])
        else:
            print("\n✅ ORDER SUCCESS")
            print("Order ID:", response.get("orderId"))
            print("Status:", response.get("status"))
            print("Executed Qty:", response.get("executedQty"))
            print("Price:", response.get("price"))

            logging.info(f"Response: {response}")

    except Exception as e:
        print("\n❌ ERROR:", str(e))
        logging.error(str(e))


if __name__ == "__main__":
    main()