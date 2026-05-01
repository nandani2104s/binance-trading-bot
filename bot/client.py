from binance.client import Client
import logging

class BinanceTestnetClient:
    def __init__(self, api_key, api_secret):
        try:
            self.client = Client(api_key, api_secret, testnet=True)
            # Verify connectivity
            self.client.futures_account_balance()
            logging.info("Successfully connected to Binance Futures Testnet.")
        except Exception as e:
            logging.error(f"Failed to connect to Testnet: {e}")
            raise ConnectionError("Invalid API credentials or network issue.")