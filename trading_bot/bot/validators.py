"""
Input Validation Module
Validates user input and trading parameters
"""

from typing import Optional, Tuple
from .logging_config import get_logger

logger = get_logger(__name__)


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


class InputValidator:
    """
    Validates trading parameters
    """
    
    VALID_SIDES = ['BUY', 'SELL']
    VALID_ORDER_TYPES = ['MARKET', 'LIMIT']
    
    @staticmethod
    def validate_symbol(symbol: str) -> str:
        """
        Validate trading symbol
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            Validated symbol in uppercase
            
        Raises:
            ValidationError: If symbol is invalid
        """
        if not symbol:
            raise ValidationError("Symbol cannot be empty")
        
        symbol = symbol.upper().strip()
        
        # Basic validation - should be alphanumeric
        if not symbol.isalnum():
            raise ValidationError(f"Invalid symbol format: {symbol}")
        
        # Common futures symbols end with USDT
        if not symbol.endswith('USDT'):
            logger.warning(f"Symbol {symbol} does not end with USDT - ensure this is correct")
        
        logger.debug(f"Symbol validated: {symbol}")
        return symbol
    
    @staticmethod
    def validate_side(side: str) -> str:
        """
        Validate order side
        
        Args:
            side: Order side (BUY/SELL)
            
        Returns:
            Validated side in uppercase
            
        Raises:
            ValidationError: If side is invalid
        """
        if not side:
            raise ValidationError("Side cannot be empty")
        
        side = side.upper().strip()
        
        if side not in InputValidator.VALID_SIDES:
            raise ValidationError(
                f"Invalid side: {side}. Must be one of {InputValidator.VALID_SIDES}"
            )
        
        logger.debug(f"Side validated: {side}")
        return side
    
    @staticmethod
    def validate_order_type(order_type: str) -> str:
        """
        Validate order type
        
        Args:
            order_type: Order type (MARKET/LIMIT)
            
        Returns:
            Validated order type in uppercase
            
        Raises:
            ValidationError: If order type is invalid
        """
        if not order_type:
            raise ValidationError("Order type cannot be empty")
        
        order_type = order_type.upper().strip()
        
        if order_type not in InputValidator.VALID_ORDER_TYPES:
            raise ValidationError(
                f"Invalid order type: {order_type}. "
                f"Must be one of {InputValidator.VALID_ORDER_TYPES}"
            )
        
        logger.debug(f"Order type validated: {order_type}")
        return order_type
    
    @staticmethod
    def validate_quantity(quantity: str) -> float:
        """
        Validate order quantity
        
        Args:
            quantity: Order quantity as string
            
        Returns:
            Validated quantity as float
            
        Raises:
            ValidationError: If quantity is invalid
        """
        try:
            qty = float(quantity)
        except ValueError:
            raise ValidationError(f"Invalid quantity format: {quantity}")
        
        if qty <= 0:
            raise ValidationError(f"Quantity must be greater than 0, got: {qty}")
        
        logger.debug(f"Quantity validated: {qty}")
        return qty
    
    @staticmethod
    def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
        """
        Validate order price
        
        Args:
            price: Order price as string (optional)
            order_type: Order type (MARKET/LIMIT)
            
        Returns:
            Validated price as float or None
            
        Raises:
            ValidationError: If price validation fails
        """
        if order_type == 'LIMIT':
            if price is None or price.strip() == '':
                raise ValidationError("Price is required for LIMIT orders")
            
            try:
                p = float(price)
            except ValueError:
                raise ValidationError(f"Invalid price format: {price}")
            
            if p <= 0:
                raise ValidationError(f"Price must be greater than 0, got: {p}")
            
            logger.debug(f"Price validated: {p}")
            return p
        
        elif order_type == 'MARKET':
            if price is not None and price.strip() != '':
                logger.warning("Price provided for MARKET order will be ignored")
            return None
        
        return None
    
    @staticmethod
    def validate_all(
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: Optional[str] = None
    ) -> Tuple[str, str, str, float, Optional[float]]:
        """
        Validate all trading parameters
        
        Args:
            symbol: Trading pair symbol
            side: Order side
            order_type: Order type
            quantity: Order quantity
            price: Order price (optional)
            
        Returns:
            Tuple of validated parameters
            
        Raises:
            ValidationError: If any validation fails
        """
        logger.info("Validating trading parameters")
        
        try:
            validated_symbol = InputValidator.validate_symbol(symbol)
            validated_side = InputValidator.validate_side(side)
            validated_type = InputValidator.validate_order_type(order_type)
            validated_quantity = InputValidator.validate_quantity(quantity)
            validated_price = InputValidator.validate_price(price, validated_type)
            
            logger.info("All parameters validated successfully")
            
            return (
                validated_symbol,
                validated_side,
                validated_type,
                validated_quantity,
                validated_price
            )
        
        except ValidationError as e:
            logger.error(f"Validation failed: {str(e)}")
            raise
