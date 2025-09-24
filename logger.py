"""
Logging module for Binance Trading Bot
Handles comprehensive logging of API requests, responses, and errors
"""

import logging
import sys
from datetime import datetime
from typing import Optional
from config import Config

class TradingBotLogger:
    """Custom logger for the trading bot with multiple handlers"""
    
    def __init__(self, name='TradingBot'):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, Config.LOG_LEVEL))
        
        # Prevent duplicate handlers
        if not self.logger.handlers:
            self._setup_handlers()
    
    def _setup_handlers(self):
        """Set up file and console handlers"""
        
        # Create formatter
        formatter = logging.Formatter(Config.LOG_FORMAT)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        
        # File handler
        file_handler = logging.FileHandler(Config.LOG_FILE)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        
        # Add handlers to logger
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
    
    def log_api_request(self, method, endpoint, params=None):
        """Log API request details"""
        self.logger.info(f"API REQUEST - {method} {endpoint}")
        if params:
            self.logger.debug(f"Request parameters: {params}")
    
    def log_api_response(self, status_code, response_data=None):
        """Log API response details"""
        self.logger.info(f"API RESPONSE - Status: {status_code}")
        if response_data:
            self.logger.debug(f"Response data: {response_data}")
    
    def log_order_placed(self, order_type, symbol, side, quantity, price=None):
        """Log order placement"""
        price_str = f" at ${price}" if price else ""
        self.logger.info(
            f"ORDER PLACED - {order_type} {side} {quantity} {symbol}{price_str}"
        )
    
    def log_order_filled(self, order_id, symbol, side, quantity, price):
        """Log order execution"""
        self.logger.info(
            f"ORDER FILLED - ID: {order_id}, {side} {quantity} {symbol} at ${price}"
        )
    
    def log_error(self, error_type, message, details=None):
        """Log errors with context"""
        self.logger.error(f"{error_type}: {message}")
        if details:
            self.logger.error(f"Error details: {details}")
    
    def log_balance_update(self, asset, balance):
        """Log balance updates"""
        self.logger.info(f"BALANCE UPDATE - {asset}: {balance}")
    
    def log_trade_summary(self, symbol, total_trades, profit_loss=None):
        """Log trading session summary"""
        summary = f"TRADE SUMMARY - {symbol}: {total_trades} trades"
        if profit_loss is not None:
            summary += f", P&L: ${profit_loss:.2f}"
        self.logger.info(summary)
    
    def info(self, message):
        """Log info message"""
        self.logger.info(message)
    
    def debug(self, message):
        """Log debug message"""
        self.logger.debug(message)
    
    def warning(self, message):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message):
        """Log error message"""
        self.logger.error(message)

# Create a global logger instance
bot_logger = TradingBotLogger()

# Decorator for logging function calls
def log_function_call(func):
    """Decorator to log function calls"""
    def wrapper(*args, **kwargs):
        bot_logger.debug(f"Calling function: {func.__name__}")
        try:
            result = func(*args, **kwargs)
            bot_logger.debug(f"Function {func.__name__} completed successfully")
            return result
        except Exception as e:
            bot_logger.error(f"Function {func.__name__} failed: {str(e)}")
            raise
    return wrapper

# Context manager for logging operations
class LogOperation:
    """Context manager for logging operations"""
    
    def __init__(self, operation_name):
        self.operation_name = operation_name
        self.start_time: Optional[datetime] = None
    
    def __enter__(self):
        self.start_time = datetime.now()
        bot_logger.info(f"Starting operation: {self.operation_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.start_time is not None:
            duration = datetime.now() - self.start_time
            if exc_type is None:
                bot_logger.info(
                    f"Operation {self.operation_name} completed in {duration.total_seconds():.2f}s"
                )
            else:
                bot_logger.error(
                    f"Operation {self.operation_name} failed after {duration.total_seconds():.2f}s: {exc_val}"
                )