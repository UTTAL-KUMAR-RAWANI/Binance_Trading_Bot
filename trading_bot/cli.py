#!/usr/bin/env python3
"""
CLI Entry Point for Binance Futures Trading Bot
Handles command-line interface and orchestrates order placement
"""

import os
import sys
import argparse
from typing import Optional

from bot import (
    BinanceFuturesClient,
    OrderManager,
    InputValidator,
    ValidationError,
    setup_logging,
    get_logger
)


def load_credentials() -> tuple[str, str]:
    """
    Load API credentials from environment variables
    
    Returns:
        Tuple of (api_key, api_secret)
        
    Raises:
        ValueError: If credentials are not found
    """
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        raise ValueError(
            "API credentials not found. Please set BINANCE_API_KEY and "
            "BINANCE_API_SECRET environment variables."
        )
    
    return api_key, api_secret


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure argument parser
    
    Returns:
        Configured ArgumentParser
    """
    parser = argparse.ArgumentParser(
        description='Binance Futures Testnet Trading Bot',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a market buy order
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  # Place a limit sell order
  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500

Environment Variables:
  BINANCE_API_KEY      Your Binance Futures Testnet API key
  BINANCE_API_SECRET   Your Binance Futures Testnet API secret
        """
    )
    
    parser.add_argument(
        '--symbol',
        type=str,
        required=True,
        help='Trading pair symbol (e.g., BTCUSDT, ETHUSDT)'
    )
    
    parser.add_argument(
        '--side',
        type=str,
        required=True,
        choices=['BUY', 'SELL', 'buy', 'sell'],
        help='Order side: BUY or SELL'
    )
    
    parser.add_argument(
        '--type',
        type=str,
        required=True,
        choices=['MARKET', 'LIMIT', 'market', 'limit'],
        help='Order type: MARKET or LIMIT'
    )
    
    parser.add_argument(
        '--quantity',
        type=str,
        required=True,
        help='Order quantity'
    )
    
    parser.add_argument(
        '--price',
        type=str,
        default=None,
        help='Order price (required for LIMIT orders)'
    )
    
    parser.add_argument(
        '--log-level',
        type=str,
        default='INFO',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
        help='Logging level (default: INFO)'
    )
    
    parser.add_argument(
        '--log-file',
        type=str,
        default='bot.log',
        help='Log file path (default: bot.log)'
    )
    
    return parser


def main():
    """
    Main entry point for the CLI application
    """
    parser = create_parser()
    args = parser.parse_args()
    
    # Setup logging
    setup_logging(log_file=args.log_file, log_level=args.log_level)
    logger = get_logger(__name__)
    
    logger.info("Starting Binance Futures Trading Bot")
    logger.info(f"Arguments: {vars(args)}")
    
    try:
        # Load credentials
        logger.info("Loading API credentials")
        api_key, api_secret = load_credentials()
        
        # Validate input parameters
        logger.info("Validating input parameters")
        symbol, side, order_type, quantity, price = InputValidator.validate_all(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Initialize client and order manager
        logger.info("Initializing Binance client")
        client = BinanceFuturesClient(api_key, api_secret)
        order_manager = OrderManager(client)
        
        # Place order
        logger.info("Placing order")
        result = order_manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        # Format and display output
        output = order_manager.format_order_output(result)
        print(output)
        
        # Exit with appropriate code
        if result['success']:
            logger.info("Order completed successfully")
            sys.exit(0)
        else:
            logger.error("Order failed")
            sys.exit(1)
    
    except ValidationError as e:
        logger.error(f"Validation error: {str(e)}")
        print(f"\n❌ Validation Error: {str(e)}\n")
        sys.exit(1)
    
    except ValueError as e:
        logger.error(f"Error: {str(e)}")
        print(f"\n❌ Error: {str(e)}\n")
        sys.exit(1)
    
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        print("\n\n⚠️  Operation cancelled by user\n")
        sys.exit(130)
    
    except Exception as e:
        logger.exception(f"Unexpected error: {str(e)}")
        print(f"\n❌ Unexpected Error: {str(e)}\n")
        print("Please check bot.log for more details.\n")
        sys.exit(1)


if __name__ == '__main__':
    main()
