"""
Order Management Module
Handles order placement logic and response formatting
"""

from typing import Dict, Any, Optional
from .client import BinanceFuturesClient
from .logging_config import get_logger

logger = get_logger(__name__)


class OrderManager:
    """
    Manages order placement and formatting
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize OrderManager
        
        Args:
            client: BinanceFuturesClient instance
        """
        self.client = client
        logger.info("OrderManager initialized")
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Place an order with validation and formatting
        
        Args:
            symbol: Trading pair
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Order price (required for LIMIT)
            
        Returns:
            Formatted order result
        """
        try:
            # Place the order
            response = self.client.place_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )
            
            logger.info(f"Order placed successfully: {response.get('orderId')}")
            
            return {
                'success': True,
                'request': {
                    'symbol': symbol,
                    'side': side,
                    'type': order_type,
                    'quantity': quantity,
                    'price': price
                },
                'response': response
            }
            
        except ValueError as e:
            logger.error(f"Order placement failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'request': {
                    'symbol': symbol,
                    'side': side,
                    'type': order_type,
                    'quantity': quantity,
                    'price': price
                }
            }
        except Exception as e:
            logger.error(f"Unexpected error during order placement: {str(e)}")
            return {
                'success': False,
                'error': f"Unexpected error: {str(e)}",
                'request': {
                    'symbol': symbol,
                    'side': side,
                    'type': order_type,
                    'quantity': quantity,
                    'price': price
                }
            }
    
    def format_order_output(self, result: Dict[str, Any]) -> str:
        """
        Format order result for display
        
        Args:
            result: Order result dictionary
            
        Returns:
            Formatted string output
        """
        output = []
        output.append("\n" + "=" * 60)
        output.append("ORDER SUMMARY")
        output.append("=" * 60)
        
        # Request summary
        request = result.get('request', {})
        output.append("\n📋 Order Request:")
        output.append(f"  Symbol:       {request.get('symbol', 'N/A')}")
        output.append(f"  Side:         {request.get('side', 'N/A')}")
        output.append(f"  Type:         {request.get('type', 'N/A')}")
        output.append(f"  Quantity:     {request.get('quantity', 'N/A')}")
        if request.get('price'):
            output.append(f"  Price:        {request.get('price', 'N/A')}")
        
        output.append("\n" + "-" * 60)
        
        if result.get('success'):
            # Response details
            response = result.get('response', {})
            output.append("\n✅ Order Response:")
            output.append(f"  Order ID:     {response.get('orderId', 'N/A')}")
            output.append(f"  Status:       {response.get('status', 'N/A')}")
            output.append(f"  Executed Qty: {response.get('executedQty', 'N/A')}")
            
            avg_price = response.get('avgPrice', '0')
            if float(avg_price) > 0:
                output.append(f"  Avg Price:    {avg_price}")
            
            output.append(f"  Client ID:    {response.get('clientOrderId', 'N/A')}")
            output.append(f"  Update Time:  {response.get('updateTime', 'N/A')}")
            
            output.append("\n" + "=" * 60)
            output.append("✅ SUCCESS: Order placed successfully!")
        else:
            # Error details
            error = result.get('error', 'Unknown error')
            output.append("\n❌ Order Failed:")
            output.append(f"  Error: {error}")
            
            output.append("\n" + "=" * 60)
            output.append("❌ FAILED: Order could not be placed")
        
        output.append("=" * 60 + "\n")
        
        return "\n".join(output)
