# Binance Futures Testnet Trading Bot

A production-ready Python application for placing orders on Binance Futures Testnet (USDT-M). Built with clean architecture, modular design, comprehensive error handling, and detailed logging.

## 📋 Features

- ✅ **Market Orders** - Execute immediate orders at current market price
- ✅ **Limit Orders** - Place orders at specific price levels
- ✅ **USDT-M Futures** - Trade on USDT-margined futures contracts
- ✅ **Comprehensive Validation** - Input validation before API calls
- ✅ **Robust Error Handling** - Graceful handling of all error scenarios
- ✅ **Detailed Logging** - File-based logging with configurable levels
- ✅ **Clean CLI** - User-friendly command-line interface
- ✅ **Modular Architecture** - Separated concerns for maintainability

## 🏗️ Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py           # Package initialization
│   ├── client.py             # Binance API client wrapper
│   ├── orders.py             # Order placement and formatting logic
│   ├── validators.py         # Input validation
│   └── logging_config.py     # Logging configuration
├── cli.py                    # CLI entry point
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── bot.log                   # Log file (created on first run)
```

## 🚀 Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account
- API Key and Secret from testnet

### 2. Get Testnet Credentials

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com/)
2. Register and login
3. Navigate to API Management
4. Create a new API Key
5. Save your API Key and Secret Key securely

### 3. Installation

Clone or download the repository:

```bash
cd trading_bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Or install globally:

```bash
pip install requests urllib3
```

### 4. Configure API Credentials

Set environment variables with your Binance Testnet credentials:

**Linux/Mac:**
```bash
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_api_secret_here"
```

**Windows (Command Prompt):**
```cmd
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here
```

**Windows (PowerShell):**
```powershell
$env:BINANCE_API_KEY="your_api_key_here"
$env:BINANCE_API_SECRET="your_api_secret_here"
```

> **Security Note:** Never commit API keys to version control. Use environment variables or secure credential management systems.

## 📖 Usage

### Command Syntax

```bash
python cli.py --symbol SYMBOL --side SIDE --type TYPE --quantity QUANTITY [--price PRICE]
```

### Parameters

| Parameter | Required | Description | Valid Values |
|-----------|----------|-------------|--------------|
| `--symbol` | Yes | Trading pair symbol | BTCUSDT, ETHUSDT, etc. |
| `--side` | Yes | Order side | BUY, SELL |
| `--type` | Yes | Order type | MARKET, LIMIT |
| `--quantity` | Yes | Order quantity | Positive number |
| `--price` | Conditional | Order price | Required for LIMIT orders |
| `--log-level` | No | Logging verbosity | DEBUG, INFO, WARNING, ERROR (default: INFO) |
| `--log-file` | No | Log file path | Any valid path (default: bot.log) |

### Examples

#### 1. Market Buy Order

Place an immediate buy order at market price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

#### 2. Market Sell Order

Place an immediate sell order at market price:

```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

#### 3. Limit Buy Order

Place a buy order at a specific price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
```

#### 4. Limit Sell Order

Place a sell order at a specific price:

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
```

#### 5. With Debug Logging

Enable detailed debug logs:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-level DEBUG
```

#### 6. Custom Log File

Specify a custom log file location:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-file ./logs/trades.log
```

### Sample Output

**Successful Order:**
```
============================================================
ORDER SUMMARY
============================================================

📋 Order Request:
  Symbol:       BTCUSDT
  Side:         BUY
  Type:         MARKET
  Quantity:     0.001

------------------------------------------------------------

✅ Order Response:
  Order ID:     12345678
  Status:       FILLED
  Executed Qty: 0.001
  Avg Price:    96500.50
  Client ID:    web_abc123def456
  Update Time:  1708123456789

============================================================
✅ SUCCESS: Order placed successfully!
============================================================
```

**Failed Order:**
```
============================================================
ORDER SUMMARY
============================================================

📋 Order Request:
  Symbol:       BTCUSDT
  Side:         BUY
  Type:         LIMIT
  Quantity:     0.001
  Price:        50000

------------------------------------------------------------

❌ Order Failed:
  Error: API error [-1111]: Precision is over the maximum defined

============================================================
❌ FAILED: Order could not be placed
============================================================
```

## 🔍 Logging

The application maintains detailed logs in `bot.log` (or your specified log file).

### Log Levels

- **DEBUG**: Detailed information for debugging
- **INFO**: General informational messages
- **WARNING**: Warning messages (also shown in console)
- **ERROR**: Error messages (also shown in console)
- **CRITICAL**: Critical errors (also shown in console)

### What's Logged

- API requests and responses
- Parameter validation
- Order placement attempts
- Errors and exceptions
- Execution flow

### Example Log Entry

```
2024-02-16 14:30:25 - bot.client - INFO - Binance Futures client initialized
2024-02-16 14:30:25 - bot.validators - INFO - Validating trading parameters
2024-02-16 14:30:25 - bot.validators - DEBUG - Symbol validated: BTCUSDT
2024-02-16 14:30:25 - bot.validators - DEBUG - Side validated: BUY
2024-02-16 14:30:25 - bot.validators - DEBUG - Order type validated: MARKET
2024-02-16 14:30:25 - bot.validators - DEBUG - Quantity validated: 0.001
2024-02-16 14:30:25 - bot.client - INFO - Placing MARKET BUY order for 0.001 BTCUSDT
2024-02-16 14:30:26 - bot.orders - INFO - Order placed successfully: 12345678
```

## 🛡️ Error Handling

The application handles various error scenarios gracefully:

### Input Validation Errors
- Empty or invalid parameters
- Negative quantities or prices
- Missing price for LIMIT orders
- Invalid symbol format

### API Errors
- Authentication failures
- Invalid API keys
- Rate limiting
- Network timeouts
- Order precision errors
- Insufficient balance

### Network Errors
- Connection timeouts
- DNS resolution failures
- Network unavailability

All errors are logged and displayed with clear, actionable messages.

## 🔒 Security Best Practices

1. **Never commit API keys** - Use environment variables
2. **Use testnet** - Always test with testnet before going live
3. **Limit API permissions** - Only enable necessary permissions
4. **Monitor logs** - Regularly check logs for suspicious activity
5. **Secure your keys** - Store credentials in secure credential management systems

## 🧪 Testing

### Manual Testing Checklist

- [x] Market BUY order
- [x] Market SELL order
- [x] Limit BUY order
- [x] Limit SELL order
- [x] Invalid symbol handling
- [x] Missing price for LIMIT order
- [x] Negative quantity handling
- [x] Invalid API credentials
- [x] Network error handling

### Running Test Orders

1. Ensure you have testnet funds
2. Start with small quantities
3. Check logs after each order
4. Verify orders in Binance Testnet dashboard

## 🏗️ Architecture

### Design Principles

- **Separation of Concerns**: Each module has a single responsibility
- **Dependency Injection**: Components are loosely coupled
- **Error Handling**: Comprehensive try-catch blocks
- **Logging**: Detailed logging at appropriate levels
- **Validation**: Input validation before API calls

### Module Responsibilities

| Module | Responsibility |
|--------|---------------|
| `client.py` | Binance API communication and authentication |
| `orders.py` | Order placement logic and output formatting |
| `validators.py` | Input validation and sanitization |
| `logging_config.py` | Centralized logging configuration |
| `cli.py` | CLI interface and orchestration |

## 📝 Development

### Adding New Order Types

To add support for additional order types (e.g., STOP_LOSS, TAKE_PROFIT):

1. Update `validators.py` to add the new order type to `VALID_ORDER_TYPES`
2. Extend `client.py` `place_order` method to handle new parameters
3. Update `cli.py` to accept new command-line arguments
4. Add validation logic for the new order type parameters

### Extending Functionality

The modular architecture makes it easy to extend:

- Add new validators in `validators.py`
- Add new API methods in `client.py`
- Add new order types in `orders.py`
- Customize logging in `logging_config.py`

## 🐛 Troubleshooting

### Common Issues

**Issue**: `API credentials not found`
- **Solution**: Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables

**Issue**: `API error [-2014]: API-key format invalid`
- **Solution**: Verify your API key is correct and from Binance Futures Testnet

**Issue**: `API error [-1111]: Precision is over the maximum defined`
- **Solution**: Adjust quantity to match the symbol's precision requirements

**Issue**: `Connection timeout`
- **Solution**: Check your internet connection and try again

**Issue**: `Import error: No module named 'bot'`
- **Solution**: Run from the trading_bot directory: `python cli.py ...`

### Getting Help

1. Check the log file (`bot.log`) for detailed error information
2. Enable DEBUG logging: `--log-level DEBUG`
3. Verify your testnet account has sufficient balance
4. Check Binance Testnet status and API documentation

## 📄 License

This project is provided as-is for educational and testing purposes.

## ⚠️ Disclaimer

This software is for **TESTNET USE ONLY**. Do not use with real funds without thorough testing and understanding. Trading cryptocurrencies carries risk. Always:

- Test thoroughly on testnet
- Understand the code before running it
- Never share your API keys
- Start with small amounts
- Use proper risk management

## 🤝 Contributing

Contributions are welcome! Please ensure:

- Code follows the existing architecture
- All functions have docstrings
- Error handling is comprehensive
- Logging is appropriate
- Tests pass successfully

## 📚 Additional Resources

- [Binance Futures Testnet](https://testnet.binancefuture.com/)
- [Binance Futures API Documentation](https://binance-docs.github.io/apidocs/futures/en/)
- [Python Requests Documentation](https://requests.readthedocs.io/)

---

**Built with ❤️ for reliable testnet trading**
