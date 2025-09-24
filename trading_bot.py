# type: ignore
"""
Binance Trading Bot Implementation
Supports market orders, limit orders, and advanced order types on Binance Futures Testnet
"""

from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from decimal import Decimal, ROUND_DOWN
import time
from typing import Dict, List, Optional, Union

from config import Config
from logger import bot_logger, log_function_call, LogOperation


class BasicBot:
    """
    A comprehensive trading bot for Binance Futures Testnet
    Supports market, limit, stop-limit, and OCO orders
    """
    
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None, testnet: bool = True):
        """
        Initialize the trading bot
        
        Args:
            api_key: Binance API key (defaults to config)
            api_secret: Binance API secret (defaults to config)
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key or Config.API_KEY
        self.api_secret = api_secret or Config.API_SECRET
        self.testnet = testnet
        
        # Validate credentials
        if not self.api_key or not self.api_secret:
            raise ValueError("API credentials are required")
        
        # Initialize Binance client
        try:
            self.client = Client(
                api_key=self.api_key,
                api_secret=self.api_secret,
                testnet=self.testnet
            )
            bot_logger.info("Binance client initialized successfully")
            
            # Test connection
            self._test_connection()
            
        except Exception as e:
            bot_logger.log_error("Client Initialization", f"Failed to initialize client: {str(e)}")
            raise
    
    @log_function_call
    def _test_connection(self):
        """Test the connection to Binance API"""
        try:
            server_time = self.client.get_server_time()
            bot_logger.info("Connection to Binance API successful")
            bot_logger.debug(f"Server time: {server_time}")
        except Exception as e:
            bot_logger.log_error("Connection Test", f"Failed to connect to Binance API: {str(e)}")
            raise
    
    @log_function_call
    def get_account_info(self) -> Dict:
        """Get account information and balances"""
        try:
            with LogOperation("Get Account Info"):
                account_info = self.client.futures_account()
                
                # Log balance information
                for asset in account_info['assets']:
                    if float(asset['walletBalance']) > 0:
                        bot_logger.log_balance_update(
                            asset['asset'], 
                            f"Wallet: {asset['walletBalance']}, Available: {asset['availableBalance']}"
                        )
                
                return account_info
                
        except BinanceAPIException as e:
            bot_logger.log_error("API Error", f"Failed to get account info: {e}")
            raise
    
    @log_function_call
    def get_symbol_info(self, symbol: str) -> Dict:
        """Get symbol information including price filters"""
        try:
            exchange_info = self.client.futures_exchange_info()
            
            for symbol_info in exchange_info['symbols']:
                if symbol_info['symbol'] == symbol:
                    return symbol_info
            
            raise ValueError(f"Symbol {symbol} not found")
            
        except Exception as e:
            bot_logger.log_error("Symbol Info", f"Failed to get symbol info for {symbol}: {str(e)}")
            raise
    
    @log_function_call
    def get_current_price(self, symbol: str) -> float:
        """Get current price for a symbol"""
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            price = float(ticker['price'])
            bot_logger.debug(f"Current price for {symbol}: ${price}")
            return price
            
        except BinanceAPIException as e:
            bot_logger.log_error("Price Fetch", f"Failed to get price for {symbol}: {e}")
            raise
    
    def _format_quantity(self, quantity: float, step_size: str) -> str:
        """Format quantity according to symbol's step size"""
        step_decimal = Decimal(step_size)
        quantity_decimal = Decimal(str(quantity))
        
        # Round down to the nearest step size
        formatted = quantity_decimal.quantize(step_decimal, rounding=ROUND_DOWN)
        
        # Remove trailing zeros
        if '.' in str(formatted):
            formatted = formatted.normalize()
        
        return str(formatted)
    
    def _format_price(self, price: float, tick_size: str) -> str:
        """Format price according to symbol's tick size"""
        tick_decimal = Decimal(tick_size)
        price_decimal = Decimal(str(price))
        
        # Round to the nearest tick size
        formatted = price_decimal.quantize(tick_decimal)
        
        # Remove trailing zeros
        if '.' in str(formatted):
            formatted = formatted.normalize()
        
        return str(formatted)
    
    @log_function_call
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict:
        """
        Place a market order
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            
        Returns:
            Order response
        """
        try:
            with LogOperation(f"Place Market Order - {side} {quantity} {symbol}"):
                
                # Get symbol info for formatting
                symbol_info = self.get_symbol_info(symbol)
                step_size = None
                
                for filter in symbol_info['filters']:
                    if filter['filterType'] == 'LOT_SIZE':
                        step_size = filter['stepSize']
                        break
                
                if not step_size:
                    raise ValueError(f"Could not find step size for {symbol}")
                
                # Format quantity
                formatted_quantity = self._format_quantity(quantity, step_size)
                
                # Log order placement
                bot_logger.log_order_placed("MARKET", symbol, side, formatted_quantity)
                
                # Place the order
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=Client.ORDER_TYPE_MARKET,
                    quantity=formatted_quantity
                )
                
                bot_logger.log_api_response(200, f"Market order placed: {order['orderId']}")
                
                return order
                
        except BinanceOrderException as e:
            bot_logger.log_error("Order Error", f"Failed to place market order: {e}")
            raise
        except Exception as e:
            bot_logger.log_error("Market Order", f"Unexpected error: {str(e)}")
            raise
    
    @log_function_call
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float, 
                         time_in_force: str = 'GTC') -> Dict:
        """
        Place a limit order
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force ('GTC', 'IOC', 'FOK')
            
        Returns:
            Order response
        """
        try:
            with LogOperation(f"Place Limit Order - {side} {quantity} {symbol} at ${price}"):
                
                # Get symbol info for formatting
                symbol_info = self.get_symbol_info(symbol)
                step_size = None
                tick_size = None
                
                for filter in symbol_info['filters']:
                    if filter['filterType'] == 'LOT_SIZE':
                        step_size = filter['stepSize']
                    elif filter['filterType'] == 'PRICE_FILTER':
                        tick_size = filter['tickSize']
                
                if not step_size or not tick_size:
                    raise ValueError(f"Could not find step/tick size for {symbol}")
                
                # Format quantity and price
                formatted_quantity = self._format_quantity(quantity, step_size)
                formatted_price = self._format_price(price, tick_size)
                
                # Log order placement
                bot_logger.log_order_placed("LIMIT", symbol, side, formatted_quantity, formatted_price)
                
                # Place the order
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=Client.ORDER_TYPE_LIMIT,
                    quantity=formatted_quantity,
                    price=formatted_price,
                    timeInForce=time_in_force
                )
                
                bot_logger.log_api_response(200, f"Limit order placed: {order['orderId']}")
                
                return order
                
        except BinanceOrderException as e:
            bot_logger.log_error("Order Error", f"Failed to place limit order: {e}")
            raise
        except Exception as e:
            bot_logger.log_error("Limit Order", f"Unexpected error: {str(e)}")
            raise
    
    @log_function_call
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, 
                              price: float, stop_price: float, 
                              time_in_force: str = 'GTC') -> Dict:
        """
        Place a stop-limit order
        
        Args:
            symbol: Trading pair
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            price: Limit price
            stop_price: Stop price (trigger price)
            time_in_force: Time in force
            
        Returns:
            Order response
        """
        try:
            with LogOperation(f"Place Stop-Limit Order - {side} {quantity} {symbol}"):
                
                # Get symbol info for formatting
                symbol_info = self.get_symbol_info(symbol)
                step_size = None
                tick_size = None
                
                for filter in symbol_info['filters']:
                    if filter['filterType'] == 'LOT_SIZE':
                        step_size = filter['stepSize']
                    elif filter['filterType'] == 'PRICE_FILTER':
                        tick_size = filter['tickSize']
                
                if not step_size or not tick_size:
                    raise ValueError(f"Could not find step/tick size for {symbol}")
                
                # Format values
                formatted_quantity = self._format_quantity(quantity, step_size)
                formatted_price = self._format_price(price, tick_size)
                formatted_stop_price = self._format_price(stop_price, tick_size)
                
                bot_logger.info(f"Stop-Limit Order: {side} {formatted_quantity} {symbol} "
                              f"at ${formatted_price}, stop at ${formatted_stop_price}")
                
                # Place the order
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='STOP',
                    quantity=formatted_quantity,
                    price=formatted_price,
                    stopPrice=formatted_stop_price,
                    timeInForce=time_in_force
                )
                
                bot_logger.log_api_response(200, f"Stop-limit order placed: {order['orderId']}")
                
                return order
                
        except Exception as e:
            bot_logger.log_error("Stop-Limit Order", f"Failed to place stop-limit order: {str(e)}")
            raise
    
    @log_function_call
    def get_order_status(self, symbol: str, order_id: int) -> Dict:
        """Get the status of an order"""
        try:
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            bot_logger.debug(f"Order {order_id} status: {order['status']}")
            return order
            
        except Exception as e:
            bot_logger.log_error("Order Status", f"Failed to get order status: {str(e)}")
            raise
    
    @log_function_call
    def cancel_order(self, symbol: str, order_id: int) -> Dict:
        """Cancel an open order"""
        try:
            with LogOperation(f"Cancel Order {order_id}"):
                result = self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
                bot_logger.info(f"Order {order_id} cancelled successfully")
                return result
                
        except Exception as e:
            bot_logger.log_error("Cancel Order", f"Failed to cancel order: {str(e)}")
            raise
    
    @log_function_call
    def get_open_orders(self, symbol: Optional[str] = None) -> List[Dict]:
        """Get all open orders"""
        try:
            orders = self.client.futures_get_open_orders(symbol=symbol)
            bot_logger.info(f"Retrieved {len(orders)} open orders")
            return orders
            
        except Exception as e:
            bot_logger.log_error("Open Orders", f"Failed to get open orders: {str(e)}")
            raise
    
    @log_function_call
    def get_order_history(self, symbol: str, limit: int = 50) -> List[Dict]:
        """Get order history"""
        try:
            orders = self.client.futures_get_all_orders(symbol=symbol, limit=limit)
            bot_logger.info(f"Retrieved {len(orders)} orders from history")
            return orders
            
        except Exception as e:
            bot_logger.log_error("Order History", f"Failed to get order history: {str(e)}")
            raise
    
    @log_function_call
    def place_oco_order(self, symbol: str, side: str, quantity: float, 
                        price: float, stop_price: float, stop_limit_price: float,
                        time_in_force: str = 'GTC') -> Dict:
        """
        Place an OCO (One-Cancels-Other) order
        
        Args:
            symbol: Trading pair
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            price: Limit order price
            stop_price: Stop price for stop-limit order
            stop_limit_price: Limit price for stop-limit order
            time_in_force: Time in force
            
        Returns:
            Order response
        """
        try:
            with LogOperation(f"Place OCO Order - {side} {quantity} {symbol}"):
                
                # Get symbol info for formatting
                symbol_info = self.get_symbol_info(symbol)
                step_size = None
                tick_size = None
                
                for filter in symbol_info['filters']:
                    if filter['filterType'] == 'LOT_SIZE':
                        step_size = filter['stepSize']
                    elif filter['filterType'] == 'PRICE_FILTER':
                        tick_size = filter['tickSize']
                
                if not step_size or not tick_size:
                    raise ValueError(f"Could not find step/tick size for {symbol}")
                
                # Format values
                formatted_quantity = self._format_quantity(quantity, step_size)
                formatted_price = self._format_price(price, tick_size)
                formatted_stop_price = self._format_price(stop_price, tick_size)
                formatted_stop_limit_price = self._format_price(stop_limit_price, tick_size)
                
                bot_logger.info(f"OCO Order: {side} {formatted_quantity} {symbol} ")
                bot_logger.info(f"  Limit: ${formatted_price}")
                bot_logger.info(f"  Stop: ${formatted_stop_price}, Stop-Limit: ${formatted_stop_limit_price}")
                
                # Note: OCO orders in futures require different approach
                # We'll create a bracket order using two separate orders
                try:
                    # First, place the limit order
                    limit_order = self.place_limit_order(
                        symbol=symbol,
                        side=side,
                        quantity=quantity,
                        price=price,
                        time_in_force=time_in_force
                    )
                    
                    # Then place a stop-limit order for the opposite side
                    # This simulates OCO behavior
                    opposite_side = 'SELL' if side == 'BUY' else 'BUY'
                    
                    stop_order = self.place_stop_limit_order(
                        symbol=symbol,
                        side=opposite_side,
                        quantity=quantity,
                        price=stop_limit_price,
                        stop_price=stop_price,
                        time_in_force=time_in_force
                    )
                    
                    oco_response = {
                        'type': 'OCO_SIMULATION',
                        'limit_order': limit_order,
                        'stop_order': stop_order,
                        'symbol': symbol,
                        'side': side,
                        'quantity': formatted_quantity
                    }
                    
                    bot_logger.info(f"OCO order simulation created with limit order {limit_order['orderId']} and stop order {stop_order['orderId']}")
                    
                    return oco_response
                    
                except Exception as inner_e:
                    bot_logger.warning(f"OCO simulation failed, falling back to stop-limit order: {str(inner_e)}")
                    # Fallback to a single stop-limit order
                    return self.place_stop_limit_order(
                        symbol=symbol,
                        side=side,
                        quantity=quantity,
                        price=stop_limit_price,
                        stop_price=stop_price,
                        time_in_force=time_in_force
                    )
                
        except Exception as e:
            bot_logger.log_error("OCO Order", f"Failed to place OCO order: {str(e)}")
            raise
    
    @log_function_call
    def place_twap_order(self, symbol: str, side: str, total_quantity: float, 
                        duration_minutes: int = 60, slice_count: int = 10) -> List[Dict]:
        """
        Place a TWAP (Time-Weighted Average Price) order
        Splits a large order into smaller chunks over time
        
        Args:
            symbol: Trading pair
            side: 'BUY' or 'SELL'
            total_quantity: Total quantity to trade
            duration_minutes: Duration over which to execute (minutes)
            slice_count: Number of order slices
            
        Returns:
            List of order responses
        """
        try:
            with LogOperation(f"Place TWAP Order - {side} {total_quantity} {symbol}"):
                
                # Calculate order parameters
                slice_quantity = total_quantity / slice_count
                interval_seconds = (duration_minutes * 60) / slice_count
                
                bot_logger.info(f"TWAP Order: {slice_count} orders of {slice_quantity} {symbol} ")
                bot_logger.info(f"Interval: {interval_seconds:.1f} seconds")
                
                orders = []
                
                for i in range(slice_count):
                    try:
                        # Place market order for each slice
                        order = self.place_market_order(
                            symbol=symbol,
                            side=side,
                            quantity=slice_quantity
                        )
                        
                        orders.append(order)
                        bot_logger.info(f"TWAP slice {i+1}/{slice_count} placed: {order['orderId']}")
                        
                        # Wait for the next interval (except for the last order)
                        if i < slice_count - 1:
                            bot_logger.debug(f"Waiting {interval_seconds:.1f} seconds for next slice")
                            time.sleep(interval_seconds)
                            
                    except Exception as slice_error:
                        bot_logger.log_error("TWAP Slice", f"Failed to place slice {i+1}: {str(slice_error)}")
                        # Continue with remaining slices
                        continue
                
                bot_logger.info(f"TWAP order completed: {len(orders)}/{slice_count} slices executed")
                
                return orders
                
        except Exception as e:
            bot_logger.log_error("TWAP Order", f"Failed to execute TWAP order: {str(e)}")
            raise