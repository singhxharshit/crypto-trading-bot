# type: ignore
"""
Configuration module for Binance Trading Bot
Handles API credentials, settings, and constants
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")
USE_TESTNET = os.getenv("BINANCE_TESTNET", "True").lower() == "true"

class Config:
    """Configuration class for the trading bot"""
    
    # Binance API Configuration
    API_KEY = BINANCE_API_KEY
    API_SECRET = BINANCE_API_SECRET
    
    # Testnet Configuration
    TESTNET = USE_TESTNET
    TESTNET_BASE_URL = 'https://testnet.binancefuture.com'
    
    # Trading Configuration
    DEFAULT_SYMBOL = 'BTCUSDT'
    MIN_ORDER_SIZE = 0.001
    MAX_ORDER_SIZE = 100.0
    
    # Logging Configuration
    LOG_LEVEL = 'INFO'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    LOG_FILE = 'trading_bot.log'
    
    # Order Types
    ORDER_TYPE_MARKET = 'MARKET'
    ORDER_TYPE_LIMIT = 'LIMIT'
    ORDER_TYPE_STOP_LOSS_LIMIT = 'STOP_LOSS_LIMIT'
    ORDER_TYPE_OCO = 'OCO'
    
    # Order Sides
    SIDE_BUY = 'BUY'
    SIDE_SELL = 'SELL'
    
    # Time in Force
    TIME_IN_FORCE_GTC = 'GTC'  # Good Till Cancelled
    TIME_IN_FORCE_IOC = 'IOC'  # Immediate or Cancel
    TIME_IN_FORCE_FOK = 'FOK'  # Fill or Kill
    
    @classmethod
    def validate_credentials(cls):
        """Validate that API credentials are provided"""
        if not BINANCE_API_KEY or not BINANCE_API_SECRET:
            raise ValueError(
                "API credentials not found. Please set BINANCE_API_KEY and "
                "BINANCE_API_SECRET environment variables or create a .env file."
            )
        return True
    
    @classmethod
    def get_symbols_info(cls):
        """Get information about commonly traded symbols"""
        return {
            'BTCUSDT': {'min_qty': 0.001, 'step_size': 0.001, 'tick_size': 0.1},
            'ETHUSDT': {'min_qty': 0.001, 'step_size': 0.001, 'tick_size': 0.01},
            'ADAUSDT': {'min_qty': 1, 'step_size': 1, 'tick_size': 0.0001},
            'BNBUSDT': {'min_qty': 0.001, 'step_size': 0.001, 'tick_size': 0.01},
            'DOGEUSDT': {'min_qty': 1, 'step_size': 1, 'tick_size': 0.00001}
        }

# Validation on import
if not BINANCE_API_KEY or not BINANCE_API_SECRET:
    print("Warning: API credentials not found. Please set BINANCE_API_KEY and ")
    print("BINANCE_API_SECRET environment variables or create a .env file.")
    print("Please create a .env file with your Binance Testnet API credentials.")
    print("Example:")
    print("BINANCE_API_KEY=your_testnet_api_key")
    print("BINANCE_API_SECRET=your_testnet_api_secret")