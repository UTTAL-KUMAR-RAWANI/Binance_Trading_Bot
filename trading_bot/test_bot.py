#!/usr/bin/env python3
"""
Test Script for Binance Futures Trading Bot
Validates the installation and basic functionality
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot import (
    InputValidator,
    ValidationError,
    setup_logging
)


def test_validators():
    """Test input validation functions"""
    print("Testing Input Validators...")
    print("-" * 60)
    
    # Test symbol validation
    try:
        symbol = InputValidator.validate_symbol("BTCUSDT")
        print(f"✅ Symbol validation: {symbol}")
    except ValidationError as e:
        print(f"❌ Symbol validation failed: {e}")
    
    # Test side validation
    try:
        side = InputValidator.validate_side("BUY")
        print(f"✅ Side validation: {side}")
    except ValidationError as e:
        print(f"❌ Side validation failed: {e}")
    
    # Test order type validation
    try:
        order_type = InputValidator.validate_order_type("MARKET")
        print(f"✅ Order type validation: {order_type}")
    except ValidationError as e:
        print(f"❌ Order type validation failed: {e}")
    
    # Test quantity validation
    try:
        quantity = InputValidator.validate_quantity("0.001")
        print(f"✅ Quantity validation: {quantity}")
    except ValidationError as e:
        print(f"❌ Quantity validation failed: {e}")
    
    # Test price validation for LIMIT
    try:
        price = InputValidator.validate_price("95000", "LIMIT")
        print(f"✅ Price validation: {price}")
    except ValidationError as e:
        print(f"❌ Price validation failed: {e}")
    
    # Test price validation for MARKET (should be None)
    try:
        price = InputValidator.validate_price(None, "MARKET")
        print(f"✅ Price validation (MARKET): {price}")
    except ValidationError as e:
        print(f"❌ Price validation failed: {e}")
    
    print()


def test_error_handling():
    """Test error handling"""
    print("Testing Error Handling...")
    print("-" * 60)
    
    # Test invalid symbol
    try:
        InputValidator.validate_symbol("")
        print("❌ Should have raised ValidationError for empty symbol")
    except ValidationError as e:
        print(f"✅ Empty symbol caught: {e}")
    
    # Test invalid side
    try:
        InputValidator.validate_side("INVALID")
        print("❌ Should have raised ValidationError for invalid side")
    except ValidationError as e:
        print(f"✅ Invalid side caught: {e}")
    
    # Test negative quantity
    try:
        InputValidator.validate_quantity("-1")
        print("❌ Should have raised ValidationError for negative quantity")
    except ValidationError as e:
        print(f"✅ Negative quantity caught: {e}")
    
    # Test missing price for LIMIT
    try:
        InputValidator.validate_price(None, "LIMIT")
        print("❌ Should have raised ValidationError for missing price")
    except ValidationError as e:
        print(f"✅ Missing price for LIMIT caught: {e}")
    
    print()


def test_logging():
    """Test logging setup"""
    print("Testing Logging Setup...")
    print("-" * 60)
    
    try:
        setup_logging(log_file="test.log", log_level="INFO")
        print("✅ Logging initialized successfully")
        print(f"✅ Log file created: test.log")
        
        # Clean up
        if os.path.exists("test.log"):
            os.remove("test.log")
            print("✅ Test log file cleaned up")
    except Exception as e:
        print(f"❌ Logging setup failed: {e}")
    
    print()


def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("BINANCE FUTURES TRADING BOT - VALIDATION TESTS")
    print("=" * 60 + "\n")
    
    test_validators()
    test_error_handling()
    test_logging()
    
    print("=" * 60)
    print("ALL TESTS COMPLETED")
    print("=" * 60 + "\n")
    
    print("Next steps:")
    print("1. Set your API credentials:")
    print("   export BINANCE_API_KEY='your_key'")
    print("   export BINANCE_API_SECRET='your_secret'")
    print("2. Run a test order:")
    print("   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001")
    print()


if __name__ == '__main__':
    main()
