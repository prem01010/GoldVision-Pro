"""
MT5 Connection Test Script
Tests the MetaTrader5 connection with detailed error reporting
"""

import MetaTrader5 as mt5
from dotenv import load_dotenv
import os
from datetime import datetime

# Color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    """Print a formatted header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(60)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 60}{Colors.END}\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")

def print_info(text):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ️  {text}{Colors.END}")

def test_mt5_connection():
    """Main test function"""
    
    print_header("MT5 Connection Test")
    
    # Load environment variables
    load_dotenv()
    
    # Get credentials
    try:
        login = int(os.getenv("MT5_LOGIN"))
        password = os.getenv("MT5_PASSWORD")
        server = os.getenv("MT5_SERVER")
    except (ValueError, TypeError):
        print_error("Failed to load credentials from .env file")
        print_info("Make sure .env file exists with:")
        print("   MT5_LOGIN=your_login")
        print("   MT5_PASSWORD=your_password")
        print("   MT5_SERVER=your_server")
        return False
    
    print_info(f"Attempting to connect to:")
    print(f"   Server: {server}")
    print(f"   Login: {login}")
    
    # Step 1: Initialize MT5
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Step 1: Initializing MT5{Colors.END}")
    print("─" * 60)
    
    if not mt5.initialize():
        error_code = mt5.last_error()
        print_error(f"MT5 initialize() failed with error code: {error_code}")
        print_warning("Possible issues:")
        print("   1. You're not running on Windows")
        print("   2. MT5 terminal is not installed")
        print("   3. MT5 terminal is not running")
        print_info("Download MT5 from: https://www.metatrader5.com/en/download")
        return False
    
    print_success("MT5 initialized successfully")
    
    # Step 2: Attempt login
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Step 2: Logging in{Colors.END}")
    print("─" * 60)
    
    authorized = mt5.login(login, password=password, server=server)
    
    if not authorized:
        error_code = mt5.last_error()
        print_error(f"Login failed with error code: {error_code}")
        print_warning("Possible issues:")
        print("   1. Wrong login number")
        print("   2. Wrong password")
        print("   3. Wrong server name")
        print("   4. Account doesn't exist or is disabled")
        mt5.shutdown()
        return False
    
    print_success("Logged in successfully")
    
    # Step 3: Get account info
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Step 3: Retrieving Account Information{Colors.END}")
    print("─" * 60)
    
    account_info = mt5.account_info()
    if account_info:
        print_success("Account information retrieved")
        print(f"\n{Colors.BOLD}📊 Account Details:{Colors.END}")
        print(f"   Name: {account_info.name}")
        print(f"   Login: {account_info.login}")
        print(f"   Server: {account_info.server}")
        print(f"   Company: {account_info.company}")
        print(f"   Currency: {account_info.currency}")
        print(f"   Leverage: 1:{account_info.leverage}")
        print(f"   Balance: ${account_info.balance:,.2f}")
        print(f"   Equity: ${account_info.equity:,.2f}")
        print(f"   Margin: ${account_info.margin:,.2f}")
        print(f"   Free Margin: ${account_info.margin_free:,.2f}")
        print(f"   Profit: ${account_info.profit:,.2f}")
        print(f"   Trade Mode: {account_info.trade_mode}")
        print(f"   Trade Allowed: {account_info.trade_allowed}")
    else:
        print_error("Failed to get account information")
        mt5.shutdown()
        return False
    
    # Step 4: Test symbol access
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Step 4: Testing Symbol Access{Colors.END}")
    print("─" * 60)
    
    symbols_to_test = ["XAUUSD", "EURUSD", "BTCUSD"]
    
    for symbol in symbols_to_test:
        tick = mt5.symbol_info_tick(symbol)
        if tick:
            print_success(f"{symbol} - Bid: {tick.bid}, Ask: {tick.ask}")
        else:
            print_warning(f"{symbol} - Not available (might not be in Market Watch)")
    
    # Step 5: Get terminal info
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Step 5: Terminal Information{Colors.END}")
    print("─" * 60)
    
    terminal_info = mt5.terminal_info()
    if terminal_info:
        print_success("Terminal information retrieved")
        print(f"\n{Colors.BOLD}🖥️ Terminal Details:{Colors.END}")
        print(f"   Company: {terminal_info.company}")
        print(f"   Name: {terminal_info.name}")
        print(f"   Path: {terminal_info.path}")
        print(f"   Data Path: {terminal_info.data_path}")
        print(f"   Build: {terminal_info.build}")
        print(f"   Connected: {terminal_info.connected}")
        print(f"   Trade Allowed: {terminal_info.trade_allowed}")
        print(f"   Email Enabled: {terminal_info.email_enabled}")
    else:
        print_warning("Failed to get terminal information")
    
    # Step 6: Test historical data
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Step 6: Testing Historical Data{Colors.END}")
    print("─" * 60)
    
    symbol = "XAUUSD"
    rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M1, 0, 10)
    
    if rates is not None and len(rates) > 0:
        print_success(f"Retrieved {len(rates)} bars of historical data for {symbol}")
        print(f"\n{Colors.BOLD}📈 Latest Bar:{Colors.END}")
        latest = rates[-1]
        bar_time = datetime.fromtimestamp(latest['time'])
        print(f"   Time: {bar_time}")
        print(f"   Open: {latest['open']}")
        print(f"   High: {latest['high']}")
        print(f"   Low: {latest['low']}")
        print(f"   Close: {latest['close']}")
        print(f"   Volume: {latest['tick_volume']}")
    else:
        print_warning(f"Failed to get historical data for {symbol}")
    
    # Cleanup
    print("\n" + "─" * 60)
    print(f"{Colors.BOLD}Cleaning Up{Colors.END}")
    print("─" * 60)
    
    mt5.shutdown()
    print_success("MT5 connection closed")
    
    # Final summary
    print_header("Test Summary")
    print_success("All tests passed!")
    print_info("Your MT5 connection is working correctly")
    print(f"\n{Colors.BOLD}Next Steps:{Colors.END}")
    print("   1. Start your FastAPI server: python -m uvicorn app.main:app --reload")
    print("   2. Access API docs: http://localhost:8000/docs")
    print("   3. Open frontend: frontend/index.html")
    
    return True

if __name__ == "__main__":
    try:
        success = test_mt5_connection()
        if not success:
            print_header("Test Failed")
            print_info("Fix the issues above and try again")
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()