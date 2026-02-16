"""
Binance Futures API Client
Handles authentication and API communication with Binance Futures Testnet
"""

import time
import hmac
import hashlib
from typing import Dict, Any, Optional
from urllib.parse import urlencode
import requests
from .logging_config import get_logger

logger = get_logger(__name__)


class BinanceFuturesClient:
    """
    Client for interacting with Binance Futures Testnet API
    """
    
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize Binance Futures client
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': self.api_key
        })
        logger.info("Binance Futures client initialized")
    
    def _generate_signature(self, params: Dict[str, Any]) -> str:
        """
        Generate HMAC SHA256 signature for API request
        
        Args:
            params: Request parameters
            
        Returns:
            Signature string
        """
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _send_signed_request(
        self, 
        method: str, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Send signed request to Binance API
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            params: Request parameters
            
        Returns:
            API response as dictionary
            
        Raises:
            requests.exceptions.RequestException: On network errors
            ValueError: On API errors
        """
        if params is None:
            params = {}
        
        # Add timestamp
        params['timestamp'] = int(time.time() * 1000)
        
        # Generate signature
        params['signature'] = self._generate_signature(params)
        
        url = f"{self.BASE_URL}{endpoint}"
        
        logger.info(f"Sending {method} request to {endpoint}")
        logger.debug(f"Request parameters: {params}")
        
        try:
            if method == 'GET':
                response = self.session.get(url, params=params, timeout=10)
            elif method == 'POST':
                response = self.session.post(url, params=params, timeout=10)
            elif method == 'DELETE':
                response = self.session.delete(url, params=params, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            # Log response
            logger.debug(f"Response status: {response.status_code}")
            logger.debug(f"Response body: {response.text}")
            
            # Check for errors
            if response.status_code != 200:
                error_data = response.json() if response.text else {}
                error_msg = error_data.get('msg', 'Unknown error')
                error_code = error_data.get('code', 'N/A')
                logger.error(f"API error [{error_code}]: {error_msg}")
                raise ValueError(f"API error [{error_code}]: {error_msg}")
            
            return response.json()
            
        except requests.exceptions.Timeout:
            logger.error("Request timeout")
            raise ValueError("Request timeout - please try again")
        except requests.exceptions.ConnectionError:
            logger.error("Connection error")
            raise ValueError("Connection error - please check your internet connection")
        except requests.exceptions.RequestException as e:
            logger.error(f"Request error: {str(e)}")
            raise ValueError(f"Request error: {str(e)}")
    
    def get_exchange_info(self, symbol: Optional[str] = None) -> Dict[str, Any]:
        """
        Get exchange information
        
        Args:
            symbol: Trading pair symbol (optional)
            
        Returns:
            Exchange information
        """
        endpoint = "/fapi/v1/exchangeInfo"
        params = {}
        if symbol:
            params['symbol'] = symbol
        
        try:
            response = self.session.get(
                f"{self.BASE_URL}{endpoint}", 
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching exchange info: {str(e)}")
            raise ValueError(f"Error fetching exchange info: {str(e)}")
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Place an order on Binance Futures
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            time_in_force: Time in force (default: GTC)
            
        Returns:
            Order response
        """
        endpoint = "/fapi/v1/order"
        
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity
        }
        
        if order_type == 'LIMIT':
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params['price'] = price
            params['timeInForce'] = time_in_force
        
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}")
        
        return self._send_signed_request('POST', endpoint, params)
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information
        
        Returns:
            Account information
        """
        endpoint = "/fapi/v2/account"
        logger.info("Fetching account information")
        return self._send_signed_request('GET', endpoint)
    
    def get_position_info(self, symbol: Optional[str] = None) -> Dict[str, Any]:
        """
        Get position information
        
        Args:
            symbol: Trading pair symbol (optional)
            
        Returns:
            Position information
        """
        endpoint = "/fapi/v2/positionRisk"
        params = {}
        if symbol:
            params['symbol'] = symbol
        
        logger.info(f"Fetching position information for {symbol if symbol else 'all symbols'}")
        return self._send_signed_request('GET', endpoint, params)
