import argparse
import logging
from bot.client import BinanceClient
from bot.orders import create_order
from bot.validators import validate_order
from bot.logging_config import setup_logging

import os
print("STARTING BOT...")
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_order(args.type, args.price, args.quantity)

        client = BinanceClient(API_KEY, API_SECRET)

        print("\n📌 Order Request:")
        print(vars(args))

        order = create_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n✅ Order Response:")
        print(f"Order ID     : {order.get('orderId')}")
        print(f"Symbol       : {order.get('symbol')}")
        print(f"Side         : {order.get('side')}")
        print(f"Type         : {order.get('type')}")
        print(f"Status       : {order.get('status')}")
        print(f"Executed Qty : {order.get('executedQty')}")
        print(f"Avg Price    : {order.get('avgPrice')}")
        logging.info(
        f"OrderID={order.get('orderId')} | "
        f"Symbol={order.get('symbol')} | "
        f"Side={order.get('side')} | "
        f"Type={order.get('type')} | "
        f"Status={order.get('status')} | "
        f"Qty={order.get('executedQty')} | "
        f"Price={order.get('avgPrice')}"
        )

    except Exception as e:
        print("\n❌ Error:", e)
        logging.error(f"ERROR: {str(e)}")

if __name__ == "__main__":
    main()