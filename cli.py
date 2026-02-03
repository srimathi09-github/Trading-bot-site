import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_inputs

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    validate_inputs(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    client = get_client()

    order = {
        "symbol": args.symbol,
        "side": args.side,
        "type": args.type,
        "quantity": args.quantity,
    }

    if args.type == "LIMIT":
        order["price"] = args.price
        order["timeInForce"] = "GTC"

    response = place_order(client, order)

    print("\n✅ Order Placed Successfully")
    print(f"Order ID     : {response.get('orderId')}")
    print(f"Status       : {response.get('status')}")
    print(f"Executed Qty : {response.get('executedQty')}")
    print(f"Avg Price    : {response.get('avgPrice')}")

if __name__ == "__main__":
    main()
  