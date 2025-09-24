#!/usr/bin/env python3
"""
Binance Futures Trading Bot - Main Entry Point
A comprehensive trading bot for Binance Futures Testnet

Features:
- Market and Limit Orders
- Stop-Limit and OCO Orders
- TWAP (Time-Weighted Average Price) Orders
- Interactive CLI Interface
- Comprehensive Logging
- Input Validation and Error Handling

Usage:
    python main.py

Requirements:
    - Python 3.7+
    - Binance Testnet API credentials
    - Required packages: pip install -r requirements.txt

Setup:
    1. Create a .env file with your API credentials:
       BINANCE_API_KEY=your_testnet_api_key
       BINANCE_API_SECRET=your_testnet_api_secret
    
    2. Run the bot:
       python main.py

Author: Trading Bot
Version: 1.0.0
"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from cli_interface import TradingBotCLI
    from config import Config
    from logger import bot_logger
    from colorama import init, Fore, Style
    
    # Initialize colorama
    init(autoreset=True)
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Please install required dependencies:")
    print("pip install -r requirements.txt")
    sys.exit(1)

def check_environment():
    """Check if the environment is properly configured"""
    errors = []
    
    # Check if .env file exists or environment variables are set
    env_file = current_dir / '.env'
    
    if not env_file.exists():
        if not (os.getenv('BINANCE_API_KEY') and os.getenv('BINANCE_API_SECRET')):
            errors.append("No .env file found and API credentials not set in environment")
    
    # Check Python version
    if sys.version_info < (3, 7):
        errors.append("Python 3.7+ is required")
    
    return errors

def print_welcome():
    """Print welcome message and setup instructions"""
    print(f"{Fore.CYAN}{'='*70}")
    print(f"{Fore.CYAN}    🚀 BINANCE FUTURES TRADING BOT (TESTNET) 🚀")
    print(f"{Fore.CYAN}{'='*70}")
    print(f"{Fore.YELLOW}Version: 1.0.0")
    print(f"{Fore.YELLOW}Environment: Binance Futures Testnet")
    print(f"{Fore.YELLOW}Python Version: {sys.version.split()[0]}")
    print(f"{Fore.CYAN}{'='*70}")

def print_setup_instructions():
    """Print setup instructions for new users"""
    print(f"\n{Fore.WHITE}{Style.BRIGHT}📋 SETUP INSTRUCTIONS:")
    print(f"{Fore.CYAN}1. Register at Binance Futures Testnet:")
    print(f"{Fore.WHITE}   https://testnet.binancefuture.com/")
    print(f"\n{Fore.CYAN}2. Generate API credentials in your testnet account")
    print(f"\n{Fore.CYAN}3. Create a .env file in this directory with:")
    print(f"{Fore.WHITE}   BINANCE_API_KEY=your_testnet_api_key")
    print(f"{Fore.WHITE}   BINANCE_API_SECRET=your_testnet_api_secret")
    print(f"\n{Fore.CYAN}4. Install dependencies:")
    print(f"{Fore.WHITE}   pip install -r requirements.txt")
    print(f"\n{Fore.CYAN}5. Run the bot:")
    print(f"{Fore.WHITE}   python main.py")

def print_features():
    """Print bot features"""
    print(f"\n{Fore.WHITE}{Style.BRIGHT}✨ BOT FEATURES:")
    print(f"{Fore.GREEN}✅ Market Orders - Execute immediately at current market price")
    print(f"{Fore.GREEN}✅ Limit Orders - Set specific price for order execution")
    print(f"{Fore.GREEN}✅ Stop-Limit Orders - Trigger orders at specific price levels")
    print(f"{Fore.GREEN}✅ OCO Orders - One-Cancels-Other order pairs")
    print(f"{Fore.GREEN}✅ TWAP Orders - Time-Weighted Average Price execution")
    print(f"{Fore.GREEN}✅ Real-time Balance and Price Information")
    print(f"{Fore.GREEN}✅ Order Management (View, Cancel, History)")
    print(f"{Fore.GREEN}✅ Comprehensive Logging and Error Handling")
    print(f"{Fore.GREEN}✅ Interactive CLI with Input Validation")

def print_safety_warning():
    """Print safety warning for testnet usage"""
    print(f"\n{Fore.YELLOW}{Style.BRIGHT}⚠️  SAFETY NOTICE:")
    print(f"{Fore.YELLOW}• This bot is configured for TESTNET use only")
    print(f"{Fore.YELLOW}• No real money is involved - testnet uses fake USDT")
    print(f"{Fore.YELLOW}• Always double-check orders before confirmation")
    print(f"{Fore.YELLOW}• Monitor your positions and set appropriate risk limits")
    print(f"{Fore.YELLOW}• Use stop-loss orders to manage risk")

def main():
    """Main application entry point"""
    try:
        # Print welcome message
        print_welcome()
        
        # Check environment
        env_errors = check_environment()
        
        if env_errors:
            print(f"\n{Fore.RED}{Style.BRIGHT}❌ CONFIGURATION ERRORS:")
            for error in env_errors:
                print(f"{Fore.RED}• {error}")
            
            print_setup_instructions()
            
            print(f"\n{Fore.YELLOW}Please fix the above issues and run the bot again.")
            sys.exit(1)
        
        # Print features and safety info
        print_features()
        print_safety_warning()
        
        # Initialize logging
        bot_logger.info("Starting Binance Trading Bot")
        bot_logger.info(f"Python version: {sys.version}")
        bot_logger.info(f"Working directory: {os.getcwd()}")
        
        # Initialize and run the CLI
        print(f"\n{Fore.GREEN}🚀 Initializing trading bot...")
        
        cli = TradingBotCLI()
        cli.run()
        
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}👋 Bot shutdown by user")
        bot_logger.info("Bot shutdown by user (Ctrl+C)")
        sys.exit(0)
        
    except Exception as e:
        print(f"\n{Fore.RED}❌ Fatal error: {str(e)}")
        bot_logger.error(f"Fatal error in main: {str(e)}")
        
        print(f"\n{Fore.YELLOW}Please check the logs for more details: trading_bot.log")
        sys.exit(1)
    
    finally:
        bot_logger.info("Trading bot session ended")

if __name__ == "__main__":
    main()