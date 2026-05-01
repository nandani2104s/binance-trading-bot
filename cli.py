import argparse
import os
from dotenv import load_dotenv
from bot.logging_config import setup_logging
from bot.client import BinanceTestnetClient
from bot.validators import validate_order_input
from bot.orders import place_futures_order

load_dotenv()

def main():
    setup_logging()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    # 1. Credentials
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    try:
        # 2. Validation
        validate_order_input(args.symbol, args.side, args.type, args.qty, args.price)
        
        # 3. Execution
        bot_client = BinanceTestnetClient(api_key, api_secret)
        result = place_futures_order(bot_client, args.symbol, args.side, args.type, args.qty, args.price)
        
        if "error" in result:
            print(f"\n❌ FAILED: {result['error']}")
        else:
            print("\n✅ ORDER PLACED SUCCESSFULLY")
            print(f"OrderID: {result['orderId']}\nStatus: {result['status']}\nAvgPrice: {result.get('avgPrice', 'N/A')}")
            
    except Exception as e:
        print(f"\n❌ ERROR: {e}")

if __name__ == "__main__":
    main()