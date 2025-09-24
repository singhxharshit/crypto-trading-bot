"""
Test script to verify bot functionality
This script tests the bot without API credentials to ensure modules work correctly
"""

import sys
from unittest.mock import MagicMock, patch

def test_imports():
    """Test that all modules can be imported"""
    print("🔍 Testing module imports...")
    
    try:
        from config import Config
        print("✅ Config module imported")
        
        from logger import bot_logger
        print("✅ Logger module imported")
        
        # Mock the binance client to test without credentials
        with patch('trading_bot.Client'):
            from trading_bot import BasicBot
            print("✅ Trading bot module imported")
        
        from cli_interface import TradingBotCLI
        print("✅ CLI interface module imported")
        
        print("🎉 All modules imported successfully!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_config():
    """Test configuration functionality"""
    print("\n🔍 Testing configuration...")
    
    try:
        from config import Config
        
        # Test constants
        assert Config.DEFAULT_SYMBOL == 'BTCUSDT'
        print("✅ Default symbol configured correctly")
        
        assert Config.TESTNET == True
        print("✅ Testnet configuration correct")
        
        # Test symbols info
        symbols_info = Config.get_symbols_info()
        assert 'BTCUSDT' in symbols_info
        print("✅ Symbols information available")
        
        print("🎉 Configuration tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_logger():
    """Test logging functionality"""
    print("\n🔍 Testing logger...")
    
    try:
        from logger import bot_logger, LogOperation, log_function_call
        
        # Test basic logging
        bot_logger.info("Test info message")
        bot_logger.debug("Test debug message")
        print("✅ Basic logging works")
        
        # Test API logging
        bot_logger.log_api_request("GET", "/api/v3/account")
        bot_logger.log_api_response(200, {"status": "success"})
        print("✅ API logging works")
        
        # Test order logging
        bot_logger.log_order_placed("MARKET", "BTCUSDT", "BUY", 0.001)
        print("✅ Order logging works")
        
        # Test context manager
        with LogOperation("Test Operation"):
            pass
        print("✅ Log operation context manager works")
        
        print("🎉 Logger tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Logger test failed: {e}")
        return False

def test_trading_bot_mock():
    """Test trading bot with mocked Binance client"""
    print("\n🔍 Testing trading bot (mocked)...")
    
    try:
        with patch('trading_bot.Client') as mock_client:
            # Mock the client methods
            mock_instance = MagicMock()
            mock_client.return_value = mock_instance
            
            # Mock server time response
            mock_instance.get_server_time.return_value = {"serverTime": 1234567890}
            
            # Mock account info
            mock_instance.futures_account.return_value = {
                "assets": [
                    {"asset": "USDT", "walletBalance": "1000.0", "availableBalance": "1000.0"}
                ]
            }
            
            # Mock symbol ticker
            mock_instance.futures_symbol_ticker.return_value = {"price": "50000.0"}
            
            # Mock exchange info
            mock_instance.futures_exchange_info.return_value = {
                "symbols": [{
                    "symbol": "BTCUSDT",
                    "filters": [
                        {"filterType": "LOT_SIZE", "stepSize": "0.001"},
                        {"filterType": "PRICE_FILTER", "tickSize": "0.1"}
                    ]
                }]
            }
            
            from trading_bot import BasicBot
            
            # Test bot initialization
            bot = BasicBot(api_key="test_key", api_secret="test_secret")
            print("✅ Bot initialized with mock client")
            
            # Test price fetching
            price = bot.get_current_price("BTCUSDT")
            assert price == 50000.0
            print("✅ Price fetching works")
            
            # Test symbol info
            symbol_info = bot.get_symbol_info("BTCUSDT")
            assert symbol_info["symbol"] == "BTCUSDT"
            print("✅ Symbol info retrieval works")
            
            # Test quantity formatting
            formatted = bot._format_quantity(0.0015, "0.001")
            assert formatted == "0.001"
            print("✅ Quantity formatting works")
            
            # Test price formatting
            formatted = bot._format_price(50000.55, "0.1")
            assert formatted == "50000.6"
            print("✅ Price formatting works")
            
        print("🎉 Trading bot mock tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Trading bot test failed: {e}")
        return False

def test_cli_validation():
    """Test CLI input validation functions"""
    print("\n🔍 Testing CLI validation...")
    
    try:
        from cli_interface import TradingBotCLI
        
        cli = TradingBotCLI()
        
        # Test positive number validation
        assert cli.validate_positive_number(10.5) == True
        assert cli.validate_positive_number(-5) == False
        assert cli.validate_positive_number(0) == False
        print("✅ Positive number validation works")
        
        # Test side validation
        assert cli.validate_side("BUY") == True
        assert cli.validate_side("SELL") == True
        assert cli.validate_side("buy") == True  # Should handle case conversion
        assert cli.validate_side("INVALID") == False
        print("✅ Order side validation works")
        
        # Test symbol validation
        assert cli.validate_symbol("BTCUSDT") == True
        assert cli.validate_symbol("ETHUSDT") == True
        assert cli.validate_symbol("btc") == False  # Too short
        assert cli.validate_symbol("BTC-USDT") == False  # Invalid characters
        print("✅ Symbol validation works")
        
        print("🎉 CLI validation tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ CLI validation test failed: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("🚀 Starting Trading Bot Tests")
    print("=" * 50)
    
    tests = [
        ("Module Imports", test_imports),
        ("Configuration", test_config),
        ("Logger", test_logger),
        ("Trading Bot (Mocked)", test_trading_bot_mock),
        ("CLI Validation", test_cli_validation)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running: {test_name}")
        print("-" * 30)
        
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ Test '{test_name}' failed with exception: {e}")
    
    print(f"\n{'='*50}")
    print(f"🎯 TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The bot is ready to use.")
        print("\n📝 Next steps:")
        print("1. Get Binance Testnet API credentials from https://testnet.binancefuture.com/")
        print("2. Create a .env file with your credentials")
        print("3. Run 'python main.py' to start the trading bot")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return False
    
    return True

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)