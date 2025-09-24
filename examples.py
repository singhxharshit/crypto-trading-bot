"""
Example usage of the Binance Trading Bot
Demonstrates various order types and bot functionality
"""

import time
from trading_bot import BasicBot
from config import Config
from logger import bot_logger

def example_basic_orders():
    """Example of basic market and limit orders"""
    print("🔥 Example: Basic Orders")
    
    try:
        # Initialize the bot
        bot = BasicBot()
        
        # Get account info
        print("📊 Getting account information...")
        account = bot.get_account_info()
        
        # Get current price
        symbol = "BTCUSDT"
        current_price = bot.get_current_price(symbol)
        print(f"💹 Current {symbol} price: ${current_price:,.2f}")
        
        # Place a small market buy order (0.001 BTC)
        print("🛒 Placing market buy order...")
        market_order = bot.place_market_order(symbol, "BUY", 0.001)
        print(f"✅ Market order placed: {market_order['orderId']}")
        
        # Place a limit sell order above current price
        limit_price = current_price * 1.02  # 2% above current price
        print(f"📊 Placing limit sell order at ${limit_price:,.2f}...")
        limit_order = bot.place_limit_order(symbol, "SELL", 0.001, limit_price)
        print(f"✅ Limit order placed: {limit_order['orderId']}")
        
        # Check open orders
        print("📋 Checking open orders...")
        open_orders = bot.get_open_orders(symbol)
        print(f"📈 Found {len(open_orders)} open orders")
        
        # Cancel the limit order after 30 seconds
        print("⏰ Waiting 30 seconds before canceling limit order...")
        time.sleep(30)
        
        if open_orders:
            print("❌ Canceling limit order...")
            bot.cancel_order(symbol, limit_order['orderId'])
            print("✅ Limit order canceled")
        
    except Exception as e:
        print(f"❌ Error in basic orders example: {e}")

def example_advanced_orders():
    """Example of advanced order types"""
    print("🚀 Example: Advanced Orders")
    
    try:
        bot = BasicBot()
        symbol = "ETHUSDT"
        
        current_price = bot.get_current_price(symbol)
        print(f"💹 Current {symbol} price: ${current_price:,.2f}")
        
        # Stop-limit order example
        stop_price = current_price * 0.95  # 5% below current price
        limit_price = current_price * 0.94  # 6% below current price
        
        print(f"⚠️ Placing stop-limit order...")
        print(f"   Stop price: ${stop_price:,.2f}")
        print(f"   Limit price: ${limit_price:,.2f}")
        
        stop_order = bot.place_stop_limit_order(
            symbol, "SELL", 0.01, limit_price, stop_price
        )
        print(f"✅ Stop-limit order placed: {stop_order['orderId']}")
        
        # OCO order example
        oco_limit_price = current_price * 1.05  # 5% above
        oco_stop_price = current_price * 0.95   # 5% below
        oco_stop_limit = current_price * 0.94   # 6% below
        
        print(f"🔄 Placing OCO order...")
        oco_order = bot.place_oco_order(
            symbol, "BUY", 0.01, oco_limit_price, 
            oco_stop_price, oco_stop_limit
        )
        print(f"✅ OCO order placed")
        
    except Exception as e:
        print(f"❌ Error in advanced orders example: {e}")

def example_twap_order():
    """Example of TWAP (Time-Weighted Average Price) order"""
    print("⏰ Example: TWAP Order")
    
    try:
        bot = BasicBot()
        symbol = "BNBUSDT"
        
        current_price = bot.get_current_price(symbol)
        print(f"💹 Current {symbol} price: ${current_price:,.2f}")
        
        # TWAP order: Buy 0.1 BNB over 5 minutes in 5 slices
        print("⏰ Placing TWAP order...")
        print("   Total quantity: 0.1 BNB")
        print("   Duration: 5 minutes")
        print("   Slices: 5")
        
        twap_orders = bot.place_twap_order(symbol, "BUY", 0.1, 5, 5)
        print(f"✅ TWAP order completed: {len(twap_orders)} orders executed")
        
    except Exception as e:
        print(f"❌ Error in TWAP order example: {e}")

def example_portfolio_management():
    """Example of portfolio and order management"""
    print("📊 Example: Portfolio Management")
    
    try:
        bot = BasicBot()
        
        # Get account balance
        print("💰 Account Balance:")
        account = bot.get_account_info()
        
        for asset in account['assets']:
            if float(asset['walletBalance']) > 0:
                print(f"   {asset['asset']}: {asset['walletBalance']} "
                      f"(Available: {asset['availableBalance']})")
        
        # Check order history for multiple symbols
        symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
        
        for symbol in symbols:
            try:
                print(f"\n📈 Recent orders for {symbol}:")
                orders = bot.get_order_history(symbol, 5)
                
                if orders:
                    for order in orders[-3:]:  # Last 3 orders
                        print(f"   {order['orderId']}: {order['side']} "
                              f"{order['origQty']} at ${order.get('price', 'Market')}")
                else:
                    print(f"   No orders found for {symbol}")
                    
            except Exception as e:
                print(f"   Error getting history for {symbol}: {e}")
        
    except Exception as e:
        print(f"❌ Error in portfolio management example: {e}")

def run_examples():
    """Run all examples"""
    print("🎯 Binance Trading Bot Examples")
    print("=" * 50)
    
    examples = [
        ("Basic Orders", example_basic_orders),
        ("Advanced Orders", example_advanced_orders),
        ("TWAP Order", example_twap_order),
        ("Portfolio Management", example_portfolio_management)
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        print(f"\n{i}. {name}")
        print("-" * 30)
        
        try:
            func()
        except Exception as e:
            print(f"❌ Example failed: {e}")
            bot_logger.error(f"Example '{name}' failed: {e}")
        
        if i < len(examples):
            print("\n⏳ Waiting 10 seconds before next example...")
            time.sleep(10)

if __name__ == "__main__":
    print("⚠️ WARNING: These examples will place real orders on Binance Testnet")
    print("Make sure you want to proceed and have sufficient testnet balance.")
    
    response = input("\nProceed with examples? (y/N): ")
    
    if response.lower() == 'y':
        run_examples()
    else:
        print("Examples cancelled.")