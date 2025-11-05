#!/usr/bin/env python3
"""
SETUP TESTER FOR AUTOMATED PHONE CALLER
This script checks if everything is set up correctly
Run this BEFORE running the main program!
"""

import sys
import os
from datetime import datetime

# Color codes for terminal output (makes it pretty!)
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_header():
    """Print a nice header"""
    print("""
    ╔═══════════════════════════════════════════════╗
    ║         AUTOMATED CALLER SETUP TESTER         ║
    ║          Checking your configuration          ║
    ╚═══════════════════════════════════════════════╝
    """)

def check_python_version():
    """Check if Python version is adequate"""
    print(f"\n{Colors.BLUE}1. Checking Python Version...{Colors.END}")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"{Colors.GREEN}   ✅ Python {version.major}.{version.minor}.{version.micro} - Good!{Colors.END}")
        return True
    else:
        print(f"{Colors.RED}   ❌ Python {version.major}.{version.minor} - Too old! Need 3.7+{Colors.END}")
        print(f"   Please update Python at: https://www.python.org/downloads/")
        return False

def check_libraries():
    """Check if required libraries are installed"""
    print(f"\n{Colors.BLUE}2. Checking Required Libraries...{Colors.END}")
    
    libraries = {
        'twilio': 'Twilio (for making calls)',
        'schedule': 'Schedule (for timing)',
        'dotenv': 'Python-dotenv (for security)'
    }
    
    all_good = True
    for lib, description in libraries.items():
        try:
            if lib == 'dotenv':
                __import__('dotenv')
            else:
                __import__(lib)
            print(f"{Colors.GREEN}   ✅ {description} - Installed!{Colors.END}")
        except ImportError:
            print(f"{Colors.RED}   ❌ {description} - Missing!{Colors.END}")
            all_good = False
    
    if not all_good:
        print(f"\n{Colors.YELLOW}   To install missing libraries, run:{Colors.END}")
        print(f"   pip install twilio schedule python-dotenv")
    
    return all_good

def check_env_file():
    """Check if .env file exists and has required fields"""
    print(f"\n{Colors.BLUE}3. Checking Configuration File (.env)...{Colors.END}")
    
    if not os.path.exists('.env'):
        print(f"{Colors.RED}   ❌ .env file not found!{Colors.END}")
        print(f"{Colors.YELLOW}   Create one using .env.template as a guide{Colors.END}")
        return False
    
    print(f"{Colors.GREEN}   ✅ .env file found!{Colors.END}")
    
    # Check contents
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = [
        'TWILIO_ACCOUNT_SID',
        'TWILIO_AUTH_TOKEN',
        'TWILIO_PHONE_NUMBER',
        'TARGET_PHONE_NUMBER'
    ]
    
    all_good = True
    for var in required_vars:
        value = os.getenv(var)
        if value and value != 'your_' + var.lower():
            # Hide sensitive info
            if 'TOKEN' in var:
                display = '*' * 10
            else:
                display = value[:4] + '***' if len(value) > 4 else '***'
            print(f"{Colors.GREEN}   ✅ {var}: {display}{Colors.END}")
        else:
            print(f"{Colors.RED}   ❌ {var}: Not set or still default!{Colors.END}")
            all_good = False
    
    return all_good

def check_twilio_connection():
    """Test connection to Twilio"""
    print(f"\n{Colors.BLUE}4. Testing Twilio Connection...{Colors.END}")
    
    try:
        from twilio.rest import Client
        from dotenv import load_dotenv
        load_dotenv()
        
        account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        
        if not account_sid or not auth_token:
            print(f"{Colors.RED}   ❌ Missing Twilio credentials!{Colors.END}")
            return False
        
        client = Client(account_sid, auth_token)
        
        # Try to fetch account details
        account = client.api.accounts(account_sid).fetch()
        print(f"{Colors.GREEN}   ✅ Connected to Twilio!{Colors.END}")
        print(f"   Account Status: {account.status}")
        
        # Check balance (if available)
        try:
            balance = client.api.accounts(account_sid).balance.fetch()
            print(f"   Balance: {balance.balance} {balance.currency}")
        except:
            print(f"   Balance: Unable to fetch (trial account?)")
        
        return True
        
    except Exception as e:
        print(f"{Colors.RED}   ❌ Failed to connect: {e}{Colors.END}")
        print(f"{Colors.YELLOW}   Check your credentials in .env file{Colors.END}")
        return False

def check_phone_numbers():
    """Validate phone number formats"""
    print(f"\n{Colors.BLUE}5. Checking Phone Numbers...{Colors.END}")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')
    target_phone = os.getenv('TARGET_PHONE_NUMBER')
    
    all_good = True
    
    # Check Twilio phone
    if twilio_phone and twilio_phone.startswith('+') and len(twilio_phone) > 10:
        print(f"{Colors.GREEN}   ✅ Twilio phone format looks good!{Colors.END}")
    else:
        print(f"{Colors.RED}   ❌ Twilio phone format issue (should start with +){Colors.END}")
        all_good = False
    
    # Check target phone
    if target_phone and target_phone.startswith('+') and len(target_phone) > 10:
        print(f"{Colors.GREEN}   ✅ Target phone format looks good!{Colors.END}")
    else:
        print(f"{Colors.RED}   ❌ Target phone format issue (should start with +){Colors.END}")
        all_good = False
    
    if not all_good:
        print(f"{Colors.YELLOW}   Phone format: +[country][number]")
        print(f"   USA example: +12025551234")
        print(f"   UK example: +442071838750{Colors.END}")
    
    return all_good

def test_call_preview():
    """Show what would happen if we made a call now"""
    print(f"\n{Colors.BLUE}6. Call Preview Test...{Colors.END}")
    
    now = datetime.now()
    hour = now.hour
    day = now.strftime('%A')
    
    print(f"   Current time: {now.strftime('%I:%M %p')}")
    print(f"   Current day: {day}")
    
    # Check if it would call now
    if hour < 9:
        print(f"{Colors.YELLOW}   📵 Would NOT call now (too early - before 9 AM){Colors.END}")
    elif hour >= 20:
        print(f"{Colors.YELLOW}   📵 Would NOT call now (too late - after 8 PM){Colors.END}")
    elif now.weekday() == 6:
        print(f"{Colors.YELLOW}   📵 Would NOT call now (Sunday){Colors.END}")
    else:
        print(f"{Colors.GREEN}   📞 Would CALL now (within allowed hours){Colors.END}")
    
    return True

def show_final_results(results):
    """Show summary of all tests"""
    print(f"\n{Colors.BLUE}{'='*50}{Colors.END}")
    print(f"\n{Colors.BLUE}FINAL RESULTS:{Colors.END}")
    
    all_passed = all(results.values())
    
    for test, passed in results.items():
        if passed:
            print(f"{Colors.GREEN}✅ {test}{Colors.END}")
        else:
            print(f"{Colors.RED}❌ {test}{Colors.END}")
    
    print(f"\n{Colors.BLUE}{'='*50}{Colors.END}")
    
    if all_passed:
        print(f"\n{Colors.GREEN}🎉 CONGRATULATIONS! Everything is set up correctly!{Colors.END}")
        print(f"{Colors.GREEN}You're ready to run: python auto_caller.py{Colors.END}")
    else:
        print(f"\n{Colors.YELLOW}⚠️  Some issues need to be fixed before running the main program.{Colors.END}")
        print(f"{Colors.YELLOW}Please fix the issues marked with ❌ above.{Colors.END}")
    
    return all_passed

def main():
    """Run all tests"""
    print_header()
    
    # Run all checks
    results = {
        "Python Version": check_python_version(),
        "Required Libraries": check_libraries(),
        "Configuration File": check_env_file(),
    }
    
    # Only test Twilio if basics are ok
    if results["Configuration File"] and results["Required Libraries"]:
        results["Twilio Connection"] = check_twilio_connection()
        results["Phone Numbers"] = check_phone_numbers()
        test_call_preview()
    else:
        print(f"\n{Colors.YELLOW}Skipping Twilio tests until basic setup is complete{Colors.END}")
    
    # Show summary
    show_final_results(results)
    
    print(f"\n{Colors.BLUE}Need help? Check the README.md file for detailed instructions!{Colors.END}")

if __name__ == "__main__":
    main()
