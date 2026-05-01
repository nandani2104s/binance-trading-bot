Binance Futures Testnet Trading Bot
A modular Python-based CLI application designed to interact with the Binance Futures Testnet (USDT-M). This project was developed as a technical assessment for the Python Developer role, focusing on clean architecture, robust error handling, and structured logging.

🚀 Features
Order Execution: Supports both MARKET and LIMIT orders.

Bi-directional: Full support for both BUY and SELL sides.

Input Validation: Pre-flight checks for symbols, quantities, and price requirements.

Resilience: Implemented Exponential Backoff to gracefully handle HTTP 429 (Rate Limit) errors.

Logging: Detailed record of API requests, responses, and exceptions stored in logs/trading.log.

Security: Environment-based credential management via python-dotenv.

🛠️ Setup Instructions
1. Prerequisites
Python 3.8 or higher

A Binance Futures Testnet account

2. Installation
Clone the repository and install the required dependencies:

Bash
# Clone the repository
git clone https://github.com/nandani2104s/binance-trading-bot.git
cd trading_bot

# Install dependencies
pip install -r requirements.txt
3. Environment Configuration
Create a .env file in the root directory and add your Testnet API credentials:

Code snippet
BINANCE_API_KEY=bR0pM5Gdc6wCgiuvM2tRkHuM3JdNT6qcGdoL71vWjes4DQmhmx9swTmaOkRJBwtp
BINANCE_API_SECRET=OYFNevi3YYwjDDOuOgkroYiW5wCBN3GVYvRrT6Qnk3XlxbNmdkSXDDys9zkFUwcW
Note: The .env file is excluded from version control via .gitignore for security.

💻 Usage Examples
The bot is controlled via cli.py. Below are the standard commands to place orders:

Place a Market Order
Bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
Place a Limit Order
Bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 75000
📂 Project Structure
Plaintext
trading_bot/
├── bot/
│   ├── client.py          # Wrapper for Binance Testnet Client
│   ├── orders.py          # Order placement and retry logic
│   ├── validators.py      # CLI input validation
│   └── logging_config.py  # Logging setup (File + Console)
├── logs/
│   └── trading.log        # Generated log file
├── cli.py                 # Application entry point
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
📝 Assumptions & Notes
Pair Support: Currently optimized for USDT-M Futures pairs.

Time in Force: LIMIT orders default to GTC (Good 'Til Canceled).

Error Handling: The system specifically monitors for 429 status codes and pauses execution to prevent temporary IP bans, ensuring high availability even during high volatility.

Submitted by
Nandani Sharan Third-year B.Tech Computer Science student at Pimpri Chinchwad University (PCU)