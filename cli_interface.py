"""# type: ignore
Command-Line Interface for Binance Trading Bot
Provides interactive menu and input validation
"""

import sys
from typing import Dict, List, Optional, Tuple, Any, Union
from colorama import init, Fore, Back, Style
from decimal import Decimal

from trading_bot import BasicBot
from config import Config
from logger import bot_logger

# Initialize colorama for cross-platform colored output
init(autoreset=True)

class TradingBotCLI:
    """Interactive command-line interface for the trading bot"""
    
    def __init__(self):
        self.bot: Optional[BasicBot] = None
        self.current_symbol = Config.DEFAULT_SYMBOL
        
    def print_header(self):
        """Print the application header"""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}       🚀 BINANCE FUTURES TRADING BOT (TESTNET) 🚀")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}Current Symbol: {self.current_symbol}")
        print(f"{Fore.GREEN}Status: {'Connected' if self.bot else 'Disconnected'}")
        print(f"{Fore.CYAN}{'='*60}\n")
    
    def print_menu(self):
        """Print the main menu"""
        print(f"{Fore.WHITE}{Style.BRIGHT}📋 MAIN MENU:")
        print(f"{Fore.CYAN}1.  💰 View Account Balance")
        print(f"{Fore.CYAN}2.  💹 Get Current Price")
        print(f"{Fore.CYAN}3.  🛒 Place Market Order")
        print(f"{Fore.CYAN}4.  📊 Place Limit Order")
        print(f"{Fore.CYAN}5.  ⚠️  Place Stop-Limit Order")
        print(f"{Fore.CYAN}6.  🔄 Place OCO Order")
        print(f"{Fore.CYAN}7.  ⏰ Place TWAP Order")
        print(f"{Fore.CYAN}8.  📋 View Open Orders")
        print(f"{Fore.CYAN}9.  📈 View Order History")
        print(f"{Fore.CYAN}10. ❌ Cancel Order")
        print(f"{Fore.CYAN}11. 🔧 Change Trading Symbol")
        print(f"{Fore.CYAN}12. 🚪 Exit")
        print(f"{Fore.WHITE}-" * 40)
    
    def get_user_input(self, prompt: str, input_type: type = str, 
                      validation_func=None, error_msg: str = "Invalid input") -> Any:
        """
        Get and validate user input
        
        Args:
            prompt: Input prompt
            input_type: Expected input type
            validation_func: Optional validation function
            error_msg: Error message for invalid input
            
        Returns:
            Validated input of the specified type
        """
        while True:
            try:
                user_input = input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}")
                
                # Handle empty input
                if not user_input.strip():
                    print(f"{Fore.RED}❌ Input cannot be empty")
                    continue
                
                # Convert to the expected type
                if input_type == float:
                    converted_input = float(user_input)
                elif input_type == int:
                    converted_input = int(user_input)
                else:
                    converted_input = str(user_input).strip()
                
                # Apply validation function if provided
                if validation_func and not validation_func(converted_input):
                    print(f"{Fore.RED}❌ {error_msg}")
                    continue
                
                return converted_input
                
            except (ValueError, TypeError):
                print(f"{Fore.RED}❌ Please enter a valid {input_type.__name__}")
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Operation cancelled by user")
                return None
    
    def validate_positive_number(self, value) -> bool:
        """Validate that a number is positive"""
        return value > 0
    
    def validate_side(self, side: str) -> bool:
        """Validate order side"""
        return side.upper() in ['BUY', 'SELL']
    
    def validate_symbol(self, symbol: str) -> bool:
        """Basic symbol validation"""
        return len(symbol) >= 6 and symbol.isalnum() and symbol.isupper()
    
    def initialize_bot(self):
        """Initialize the trading bot with API credentials"""
        try:
            print(f"{Fore.CYAN}🔌 Initializing trading bot...")
            self.bot = BasicBot()
            print(f"{Fore.GREEN}✅ Bot initialized successfully!")
            return True
            
        except ValueError as e:
            print(f"{Fore.RED}❌ Configuration Error: {str(e)}")
            print(f"{Fore.YELLOW}Please check your .env file with API credentials")
            return False
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to initialize bot: {str(e)}")
            return False
    
    def view_account_balance(self):
        """Display account balance"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            print(f"{Fore.CYAN}💰 Fetching account balance...")
            account_info = self.bot.get_account_info()
            
            print(f"\n{Fore.WHITE}{Style.BRIGHT}📊 ACCOUNT BALANCE:")
            print(f"{Fore.CYAN}{'Asset':<10} {'Wallet Balance':<15} {'Available':<15}")
            print(f"{Fore.CYAN}{'-'*45}")
            
            for asset in account_info['assets']:
                if float(asset['walletBalance']) > 0:
                    print(f"{Fore.WHITE}{asset['asset']:<10} "
                          f"{float(asset['walletBalance']):<15.8f} "
                          f"{float(asset['availableBalance']):<15.8f}")
                          
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to get account balance: {str(e)}")
    
    def get_current_price(self):
        """Display current price for the symbol"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            price = self.bot.get_current_price(self.current_symbol)
            print(f"\n{Fore.GREEN}💹 Current price for {self.current_symbol}: ${price:,.2f}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to get current price: {str(e)}")
    
    def place_market_order(self):
        """Place a market order"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            print(f"\n{Fore.WHITE}{Style.BRIGHT}🛒 PLACE MARKET ORDER")
            
            side = self.get_user_input(
                "Enter order side (BUY/SELL)",
                str,
                self.validate_side,
                "Please enter BUY or SELL"
            )
            if not side or not isinstance(side, str):
                return
            
            quantity = self.get_user_input(
                f"Enter quantity for {self.current_symbol}",
                float,
                self.validate_positive_number,
                "Quantity must be positive"
            )
            if not quantity or not isinstance(quantity, (int, float)):
                return
            
            # Confirm order
            current_price = self.bot.get_current_price(self.current_symbol)
            estimated_cost = float(quantity) * current_price
            
            print(f"\n{Fore.YELLOW}📋 ORDER CONFIRMATION:")
            print(f"Symbol: {self.current_symbol}")
            print(f"Type: MARKET")
            print(f"Side: {side.upper()}")
            print(f"Quantity: {quantity}")
            print(f"Estimated Price: ${current_price:,.2f}")
            print(f"Estimated Cost: ${estimated_cost:,.2f}")
            
            confirm = self.get_user_input("\nConfirm order (y/n)", str)
            if not confirm or not isinstance(confirm, str) or confirm.lower() != 'y':
                print(f"{Fore.YELLOW}Order cancelled")
                return
            
            # Place the order
            order = self.bot.place_market_order(self.current_symbol, side.upper(), float(quantity))
            
            print(f"\n{Fore.GREEN}✅ Market order placed successfully!")
            print(f"Order ID: {order['orderId']}")
            print(f"Status: {order['status']}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to place market order: {str(e)}")
    
    def place_limit_order(self):
        """Place a limit order"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            print(f"\n{Fore.WHITE}{Style.BRIGHT}📊 PLACE LIMIT ORDER")
            
            side = self.get_user_input(
                "Enter order side (BUY/SELL)",
                str,
                self.validate_side,
                "Please enter BUY or SELL"
            )
            if not side or not isinstance(side, str):
                return
            
            quantity = self.get_user_input(
                f"Enter quantity for {self.current_symbol}",
                float,
                self.validate_positive_number,
                "Quantity must be positive"
            )
            if not quantity or not isinstance(quantity, (int, float)):
                return
            
            current_price = self.bot.get_current_price(self.current_symbol)
            print(f"Current price: ${current_price:,.2f}")
            
            price = self.get_user_input(
                "Enter limit price",
                float,
                self.validate_positive_number,
                "Price must be positive"
            )
            if not price or not isinstance(price, (int, float)):
                return
            
            # Show order details
            total_cost = float(quantity) * float(price)
            
            print(f"\n{Fore.YELLOW}📋 ORDER CONFIRMATION:")
            print(f"Symbol: {self.current_symbol}")
            print(f"Type: LIMIT")
            print(f"Side: {str(side).upper()}")
            print(f"Quantity: {quantity}")
            print(f"Limit Price: ${float(price):,.2f}")
            print(f"Total Cost: ${total_cost:,.2f}")
            
            confirm = self.get_user_input("\nConfirm order (y/n)", str)
            if not confirm or not isinstance(confirm, str) or str(confirm).lower() != 'y':
                print(f"{Fore.YELLOW}Order cancelled")
                return
            
            # Place the order
            order = self.bot.place_limit_order(self.current_symbol, str(side).upper(), float(quantity), float(price))
            
            print(f"\n{Fore.GREEN}✅ Limit order placed successfully!")
            print(f"Order ID: {order['orderId']}")
            print(f"Status: {order['status']}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to place limit order: {str(e)}")
    
    def place_stop_limit_order(self):
        """Place a stop-limit order"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            print(f"\n{Fore.WHITE}{Style.BRIGHT}⚠️ PLACE STOP-LIMIT ORDER")
            
            side = self.get_user_input(
                "Enter order side (BUY/SELL)",
                str,
                self.validate_side,
                "Please enter BUY or SELL"
            )
            if not side:
                return
            
            quantity = self.get_user_input(
                f"Enter quantity for {self.current_symbol}",
                float,
                self.validate_positive_number,
                "Quantity must be positive"
            )
            if not quantity:
                return
            
            current_price = self.bot.get_current_price(self.current_symbol)
            print(f"Current price: ${current_price:,.2f}")
            
            stop_price = self.get_user_input(
                "Enter stop price (trigger price)",
                float,
                self.validate_positive_number,
                "Stop price must be positive"
            )
            if not stop_price:
                return
            
            limit_price = self.get_user_input(
                "Enter limit price",
                float,
                self.validate_positive_number,
                "Limit price must be positive"
            )
            if not limit_price:
                return
            
            print(f"\n{Fore.YELLOW}📋 ORDER CONFIRMATION:")
            print(f"Symbol: {self.current_symbol}")
            print(f"Type: STOP-LIMIT")
            print(f"Side: {side.upper()}")
            print(f"Quantity: {quantity}")
            print(f"Stop Price: ${stop_price:,.2f}")
            print(f"Limit Price: ${limit_price:,.2f}")
            
            confirm = self.get_user_input("\nConfirm order (y/n)", str)
            if confirm.lower() != 'y':
                print(f"{Fore.YELLOW}Order cancelled")
                return
            
            # Place the order
            order = self.bot.place_stop_limit_order(
                self.current_symbol, side.upper(), quantity, limit_price, stop_price
            )
            
            print(f"\n{Fore.GREEN}✅ Stop-limit order placed successfully!")
            print(f"Order ID: {order['orderId']}")
            print(f"Status: {order['status']}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to place stop-limit order: {str(e)}")
    
    def place_oco_order(self):
        """Place an OCO (One-Cancels-Other) order"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            print(f"\n{Fore.WHITE}{Style.BRIGHT}🔄 PLACE OCO ORDER")
            print(f"{Fore.YELLOW}Note: OCO order will be simulated using separate limit and stop orders")
            
            side = self.get_user_input(
                "Enter order side (BUY/SELL)",
                str,
                self.validate_side,
                "Please enter BUY or SELL"
            )
            if not side:
                return
            
            quantity = self.get_user_input(
                f"Enter quantity for {self.current_symbol}",
                float,
                self.validate_positive_number,
                "Quantity must be positive"
            )
            if not quantity:
                return
            
            current_price = self.bot.get_current_price(self.current_symbol)
            print(f"Current price: ${current_price:,.2f}")
            
            limit_price = self.get_user_input(
                "Enter limit order price",
                float,
                self.validate_positive_number,
                "Limit price must be positive"
            )
            if not limit_price:
                return
            
            stop_price = self.get_user_input(
                "Enter stop price",
                float,
                self.validate_positive_number,
                "Stop price must be positive"
            )
            if not stop_price:
                return
            
            stop_limit_price = self.get_user_input(
                "Enter stop-limit price",
                float,
                self.validate_positive_number,
                "Stop-limit price must be positive"
            )
            if not stop_limit_price:
                return
            
            print(f"\n{Fore.YELLOW}📋 OCO ORDER CONFIRMATION:")
            print(f"Symbol: {self.current_symbol}")
            print(f"Type: OCO (Simulated)")
            print(f"Side: {side.upper()}")
            print(f"Quantity: {quantity}")
            print(f"Limit Price: ${limit_price:,.2f}")
            print(f"Stop Price: ${stop_price:,.2f}")
            print(f"Stop-Limit Price: ${stop_limit_price:,.2f}")
            
            confirm = self.get_user_input("\nConfirm order (y/n)", str)
            if confirm.lower() != 'y':
                print(f"{Fore.YELLOW}Order cancelled")
                return
            
            # Place the OCO order
            order = self.bot.place_oco_order(
                self.current_symbol, side.upper(), quantity, 
                limit_price, stop_price, stop_limit_price
            )
            
            print(f"\n{Fore.GREEN}✅ OCO order placed successfully!")
            if order.get('type') == 'OCO_SIMULATION':
                print(f"Limit Order ID: {order['limit_order']['orderId']}")
                print(f"Stop Order ID: {order['stop_order']['orderId']}")
            else:
                print(f"Order ID: {order['orderId']}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to place OCO order: {str(e)}")
    
    def place_twap_order(self):
        """Place a TWAP (Time-Weighted Average Price) order"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            print(f"\n{Fore.WHITE}{Style.BRIGHT}⏰ PLACE TWAP ORDER")
            
            side = self.get_user_input(
                "Enter order side (BUY/SELL)",
                str,
                self.validate_side,
                "Please enter BUY or SELL"
            )
            if not side:
                return
            
            total_quantity = self.get_user_input(
                f"Enter total quantity for {self.current_symbol}",
                float,
                self.validate_positive_number,
                "Total quantity must be positive"
            )
            if not total_quantity:
                return
            
            duration = self.get_user_input(
                "Enter duration in minutes",
                int,
                lambda x: x > 0 and x <= 1440,  # Max 24 hours
                "Duration must be between 1 and 1440 minutes"
            )
            if not duration:
                return
            
            slice_count = self.get_user_input(
                "Enter number of order slices",
                int,
                lambda x: x >= 2 and x <= 100,
                "Slice count must be between 2 and 100"
            )
            if not slice_count:
                return
            
            slice_quantity = total_quantity / slice_count
            interval_minutes = duration / slice_count
            
            print(f"\n{Fore.YELLOW}📋 TWAP ORDER CONFIRMATION:")
            print(f"Symbol: {self.current_symbol}")
            print(f"Type: TWAP")
            print(f"Side: {side.upper()}")
            print(f"Total Quantity: {total_quantity}")
            print(f"Duration: {duration} minutes")
            print(f"Number of Slices: {slice_count}")
            print(f"Quantity per Slice: {slice_quantity:.6f}")
            print(f"Interval: {interval_minutes:.1f} minutes")
            
            confirm = self.get_user_input("\nConfirm order (y/n)", str)
            if confirm.lower() != 'y':
                print(f"{Fore.YELLOW}Order cancelled")
                return
            
            # Place the TWAP order
            print(f"\n{Fore.CYAN}🔄 Executing TWAP order...")
            orders = self.bot.place_twap_order(
                self.current_symbol, side.upper(), total_quantity, duration, slice_count
            )
            
            print(f"\n{Fore.GREEN}✅ TWAP order execution completed!")
            print(f"Successfully executed {len(orders)} out of {slice_count} slices")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to place TWAP order: {str(e)}")
    
    def view_open_orders(self):
        """Display open orders"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            orders = self.bot.get_open_orders(self.current_symbol)
            
            if not orders:
                print(f"\n{Fore.YELLOW}📋 No open orders for {self.current_symbol}")
                return
            
            print(f"\n{Fore.WHITE}{Style.BRIGHT}📋 OPEN ORDERS ({len(orders)}):")
            print(f"{Fore.CYAN}{'ID':<12} {'Symbol':<10} {'Side':<4} {'Type':<6} {'Quantity':<12} {'Price':<12} {'Status':<10}")
            print(f"{Fore.CYAN}{'-'*80}")
            
            for order in orders:
                print(f"{Fore.WHITE}{order['orderId']:<12} "
                      f"{order['symbol']:<10} "
                      f"{order['side']:<4} "
                      f"{order['type']:<6} "
                      f"{float(order['origQty']):<12.6f} "
                      f"{float(order.get('price', 0)):<12.2f} "
                      f"{order['status']:<10}")
                      
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to get open orders: {str(e)}")
    
    def view_order_history(self):
        """Display order history"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            limit = self.get_user_input(
                "Enter number of orders to display (default: 10)",
                int,
                lambda x: x > 0 and x <= 500,
                "Limit must be between 1 and 500"
            ) or 10
            
            orders = self.bot.get_order_history(self.current_symbol, limit)
            
            if not orders:
                print(f"\n{Fore.YELLOW}📈 No order history for {self.current_symbol}")
                return
            
            print(f"\n{Fore.WHITE}{Style.BRIGHT}📈 ORDER HISTORY ({len(orders)} orders):")
            print(f"{Fore.CYAN}{'ID':<12} {'Side':<4} {'Type':<6} {'Quantity':<12} {'Price':<12} {'Status':<10}")
            print(f"{Fore.CYAN}{'-'*70}")
            
            for order in orders[-limit:]:  # Show most recent orders first
                print(f"{Fore.WHITE}{order['orderId']:<12} "
                      f"{order['side']:<4} "
                      f"{order['type']:<6} "
                      f"{float(order['origQty']):<12.6f} "
                      f"{float(order.get('price', 0)):<12.2f} "
                      f"{order['status']:<10}")
                      
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to get order history: {str(e)}")
    
    def cancel_order(self):
        """Cancel an open order"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        try:
            # First show open orders
            self.view_open_orders()
            
            order_id = self.get_user_input(
                "Enter Order ID to cancel",
                int,
                lambda x: x > 0,
                "Order ID must be positive"
            )
            if not order_id:
                return
            
            confirm = self.get_user_input(f"\nConfirm cancellation of order {order_id} (y/n)", str)
            if confirm.lower() != 'y':
                print(f"{Fore.YELLOW}Cancellation aborted")
                return
            
            result = self.bot.cancel_order(self.current_symbol, order_id)
            
            print(f"\n{Fore.GREEN}✅ Order {order_id} cancelled successfully!")
            print(f"Status: {result['status']}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to cancel order: {str(e)}")
    
    def change_symbol(self):
        """Change the current trading symbol"""
        if not self.bot:
            print(f"{Fore.RED}❌ Bot not initialized")
            return
            
        print(f"\n{Fore.WHITE}{Style.BRIGHT}🔧 CHANGE TRADING SYMBOL")
        print(f"{Fore.CYAN}Popular symbols: BTCUSDT, ETHUSDT, BNBUSDT, ADAUSDT, DOGEUSDT")
        
        new_symbol = self.get_user_input(
            f"Enter new symbol (current: {self.current_symbol})",
            str,
            self.validate_symbol,
            "Please enter a valid symbol (e.g., BTCUSDT)"
        )
        
        if new_symbol:
            try:
                # Test if symbol is valid by getting its price
                price = self.bot.get_current_price(new_symbol.upper())
                self.current_symbol = new_symbol.upper()
                print(f"{Fore.GREEN}✅ Symbol changed to {self.current_symbol}")
                print(f"Current price: ${price:,.2f}")
                
            except Exception as e:
                print(f"{Fore.RED}❌ Invalid symbol or failed to get price: {str(e)}")
    
    def run(self):
        """Main application loop"""
        self.print_header()
        
        # Initialize bot
        if not self.initialize_bot():
            print(f"{Fore.RED}❌ Failed to initialize bot. Exiting...")
            return
        
        print(f"{Fore.GREEN}✅ Trading bot ready!")
        
        while True:
            try:
                self.print_header()
                self.print_menu()
                
                choice = self.get_user_input("Select an option (1-12)", int)
                
                if choice == 1:
                    self.view_account_balance()
                elif choice == 2:
                    self.get_current_price()
                elif choice == 3:
                    self.place_market_order()
                elif choice == 4:
                    self.place_limit_order()
                elif choice == 5:
                    self.place_stop_limit_order()
                elif choice == 6:
                    self.place_oco_order()
                elif choice == 7:
                    self.place_twap_order()
                elif choice == 8:
                    self.view_open_orders()
                elif choice == 9:
                    self.view_order_history()
                elif choice == 10:
                    self.cancel_order()
                elif choice == 11:
                    self.change_symbol()
                elif choice == 12:
                    print(f"\n{Fore.GREEN}👋 Thank you for using the Trading Bot!")
                    sys.exit(0)
                else:
                    print(f"{Fore.RED}❌ Invalid option. Please select 1-12.")
                
                # Pause before returning to menu
                input(f"\n{Fore.CYAN}Press Enter to continue...")
                
            except KeyboardInterrupt:
                print(f"\n\n{Fore.YELLOW}👋 Goodbye!")
                sys.exit(0)
            except Exception as e:
                print(f"{Fore.RED}❌ Unexpected error: {str(e)}")
                bot_logger.error(f"CLI Error: {str(e)}")
                input(f"\n{Fore.CYAN}Press Enter to continue...")