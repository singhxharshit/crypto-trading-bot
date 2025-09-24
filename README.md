# 🚀 Binance Futures Trading Bot

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Testnet](https://img.shields.io/badge/Binance-Testnet-orange.svg)](https://testnet.binancefuture.com/)

A comprehensive trading bot for Binance Futures Testnet with support for multiple order types, interactive CLI, and advanced features.

## ✨ Features

### 🔥 Core Trading Features
- ✅ **Market Orders** - Execute immediately at current market price
- ✅ **Limit Orders** - Set specific price for order execution  
- ✅ **Stop-Limit Orders** - Advanced risk management orders
- ✅ **OCO Orders** - One-Cancels-Other order pairs
- ✅ **TWAP Orders** - Time-Weighted Average Price execution

### 💻 User Interface
- ✅ **Interactive CLI** - Beautiful, colorful command-line interface
- ✅ **Input Validation** - Comprehensive validation for all user inputs
- ✅ **Real-time Information** - Live account balance and price data
- ✅ **Order Management** - View, cancel, and track orders

### 🛡️ Safety & Quality
- ✅ **Testnet Only** - Safe testing environment with fake USDT
- ✅ **Comprehensive Logging** - Detailed logs for debugging and monitoring
- ✅ **Error Handling** - Robust error handling with user-friendly messages
- ✅ **Type Safety** - Proper type hints throughout the codebase

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- Binance Futures Testnet account

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup API Credentials
1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com/)
2. Create an account and generate API credentials
3. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
4. Edit `.env` with your credentials:
   ```
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   BINANCE_TESTNET=True
   ```

### 4. Run the Bot
```bash
python main.py
```

## 📱 Interactive CLI Interface

The bot features a beautiful, user-friendly command-line interface:

```
🚀 BINANCE FUTURES TRADING BOT (TESTNET) 🚀

📋 MAIN MENU:
1.  💰 View Account Balance
2.  💹 Get Current Price
3.  🛒 Place Market Order
4.  📊 Place Limit Order
5.  ⚠️  Place Stop-Limit Order
6.  🔄 Place OCO Order
7.  ⏰ Place TWAP Order
8.  📋 View Open Orders
9.  📈 View Order History
10. ❌ Cancel Order
11. 🔧 Change Trading Symbol
12. 🚪 Exit
```

## 🧪 Testing

Run the comprehensive test suite:
```bash
python test_bot.py
```

Run interactive feature verification:
```bash
python verify_bot.py
```

## 📂 Project Structure

```
├── main.py              # 🎯 Main entry point
├── trading_bot.py       # 🤖 Core bot implementation
├── cli_interface.py     # 💻 Interactive CLI
├── config.py           # ⚙️ Configuration management
├── logger.py           # 📝 Logging system
├── examples.py         # 📚 Usage examples
├── test_bot.py         # 🧪 Test suite
├── verify_bot.py       # ✅ Verification script
├── requirements.txt    # 📦 Dependencies
├── .env.example       # 🔑 Environment template
└── README.md          # 📖 Documentation
```

## 🎯 Order Types Supported

### Basic Orders
- **Market Orders**: Execute immediately at current market price
- **Limit Orders**: Execute at a specific price or better

### Advanced Orders
- **Stop-Limit Orders**: Trigger at stop price, execute as limit order
- **OCO Orders**: One-Cancels-Other order pairs
- **TWAP Orders**: Time-Weighted Average Price execution

## 📊 Examples

Check out `examples.py` for practical usage examples:
```bash
python examples.py
```

## ⚠️ Safety Notice

- 🟡 **TESTNET ONLY** - This bot is configured for Binance Futures Testnet
- 🟡 **NO REAL MONEY** - Uses fake USDT for safe testing
- 🟡 **EDUCATIONAL PURPOSE** - Designed for learning and testing
- 🟡 **USE AT YOUR OWN RISK** - Always verify orders before execution

## 🔧 Configuration

The bot uses environment variables for configuration:

| Variable | Description | Default |
|----------|-------------|---------|
| `BINANCE_API_KEY` | Your Binance API key | Required |
| `BINANCE_API_SECRET` | Your Binance API secret | Required |
| `BINANCE_TESTNET` | Enable testnet mode | `True` |

## 📝 Logging

All operations are logged to `trading_bot.log` with different levels:
- **INFO**: General operations and confirmations
- **DEBUG**: Detailed API requests/responses
- **ERROR**: Issues and exceptions
- **WARNING**: Important notices

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This software is for educational and testing purposes only. Trading cryptocurrencies involves risk of financial loss. The authors are not responsible for any financial losses incurred through the use of this software.

## 🆘 Support

If you encounter any issues:
1. Check the logs in `trading_bot.log`
2. Run the test suite with `python test_bot.py`
3. Verify your API credentials are correct
4. Ensure you're using the testnet environment

---

**Happy Trading! 🚀💰**