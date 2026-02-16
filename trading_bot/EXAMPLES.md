# 📚 Usage Examples

Comprehensive examples for using the Binance Futures Trading Bot.

## Basic Examples

### 1. Simple Market Buy

Buy Bitcoin at current market price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**When to use:**
- You want to buy immediately
- You don't care about the exact price
- You want guaranteed execution

### 2. Simple Market Sell

Sell Ethereum at current market price:

```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

**When to use:**
- You want to sell immediately
- You don't care about the exact price
- You want guaranteed execution

### 3. Limit Buy Order

Buy Bitcoin only if price drops to $95,000:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
```

**When to use:**
- You want to buy at a specific price or better
- You're willing to wait
- You want to set a target entry price

### 4. Limit Sell Order

Sell Ethereum only if price rises to $3,500:

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
```

**When to use:**
- You want to sell at a specific price or better
- You're willing to wait
- You want to set a target exit price

## Trading Different Pairs

### Bitcoin (BTC)
```bash
# Market buy
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Limit buy at $94,000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 94000
```

### Ethereum (ETH)
```bash
# Market sell
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01

# Limit sell at $3,600
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3600
```

### Binance Coin (BNB)
```bash
# Market buy
python cli.py --symbol BNBUSDT --side BUY --type MARKET --quantity 0.1

# Limit buy at $600
python cli.py --symbol BNBUSDT --side BUY --type LIMIT --quantity 0.1 --price 600
```

### Solana (SOL)
```bash
# Market buy
python cli.py --symbol SOLUSDT --side BUY --type MARKET --quantity 1

# Limit sell at $150
python cli.py --symbol SOLUSDT --side SELL --type LIMIT --quantity 1 --price 150
```

### Cardano (ADA)
```bash
# Market buy
python cli.py --symbol ADAUSDT --side BUY --type MARKET --quantity 100

# Limit buy at $0.50
python cli.py --symbol ADAUSDT --side BUY --type LIMIT --quantity 100 --price 0.50
```

## Advanced Usage

### Debug Mode

Enable detailed logging for troubleshooting:

```bash
python cli.py \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.001 \
  --log-level DEBUG
```

This will show:
- Detailed API requests
- Response bodies
- Validation steps
- Signature generation

### Custom Log File

Save logs to a specific location:

```bash
python cli.py \
  --symbol ETHUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 0.01 \
  --price 3500 \
  --log-file ./logs/eth_trades.log
```

**Useful for:**
- Organizing logs by symbol
- Organizing logs by date
- Keeping separate audit trails

### Batch Trading Script

Create a bash script for multiple orders:

**trade_batch.sh**:
```bash
#!/bin/bash

# Set credentials
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"

# Place multiple orders
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
sleep 2
python cli.py --symbol ETHUSDT --side BUY --type MARKET --quantity 0.01
sleep 2
python cli.py --symbol BNBUSDT --side BUY --type MARKET --quantity 0.1

echo "All orders placed!"
```

Run it:
```bash
chmod +x trade_batch.sh
./trade_batch.sh
```

## Real-World Scenarios

### Scenario 1: Dollar-Cost Averaging (DCA)

Buy small amounts regularly:

```bash
# Buy $100 worth of BTC every day
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Automate with cron (Linux/Mac)**:
```bash
# Edit crontab
crontab -e

# Add this line (runs daily at 9 AM)
0 9 * * * cd /path/to/trading_bot && python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 >> dca.log 2>&1
```

### Scenario 2: Take Profit Strategy

Sell when price reaches target:

```bash
# Set take profit at $100,000
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

### Scenario 3: Buy the Dip

Set limit orders below current price:

```bash
# Current price: $96,000
# Set buy orders at different levels
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 94000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 93000
```

### Scenario 4: Scale Out of Position

Sell portions at different price levels:

```bash
# Sell 1/3 at $98,000
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.0003 --price 98000

# Sell 1/3 at $99,000
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.0003 --price 99000

# Sell final 1/3 at $100,000
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.0004 --price 100000
```

## Error Examples

### Missing Price for Limit Order

❌ **Wrong**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001
```

**Error**: `Validation Error: Price is required for LIMIT orders`

✅ **Correct**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
```

### Invalid Quantity

❌ **Wrong**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity -0.001
```

**Error**: `Validation Error: Quantity must be greater than 0`

✅ **Correct**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Invalid Side

❌ **Wrong**:
```bash
python cli.py --symbol BTCUSDT --side LONG --type MARKET --quantity 0.001
```

**Error**: `Validation Error: Invalid side: LONG. Must be one of ['BUY', 'SELL']`

✅ **Correct**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Tips and Best Practices

### 1. Start Small
Always test with minimum quantities first:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 2. Check Logs
Review logs after each order:
```bash
tail -n 50 bot.log
```

### 3. Use Limit Orders for Better Prices
Instead of market orders, use limit orders near current price:
```bash
# Current price: $96,500
# Set limit slightly better than market
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 96400
```

### 4. Keep Track of Orders
Save important order IDs from output or logs for reference.

### 5. Test Before Real Trading
Always test thoroughly on testnet before considering real trading.

## Integration Examples

### Python Script Integration

```python
import subprocess
import json

def place_order(symbol, side, order_type, quantity, price=None):
    """Place order using CLI"""
    cmd = [
        'python', 'cli.py',
        '--symbol', symbol,
        '--side', side,
        '--type', order_type,
        '--quantity', str(quantity)
    ]
    
    if price:
        cmd.extend(['--price', str(price)])
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0

# Example usage
if place_order('BTCUSDT', 'BUY', 'MARKET', 0.001):
    print("Order successful!")
else:
    print("Order failed!")
```

### Monitoring Script

```python
import time
import subprocess

def check_price_and_buy(symbol, target_price, quantity):
    """Buy if price drops to target"""
    while True:
        # Get current price (implement this)
        current_price = get_current_price(symbol)
        
        if current_price <= target_price:
            subprocess.run([
                'python', 'cli.py',
                '--symbol', symbol,
                '--side', 'BUY',
                '--type', 'MARKET',
                '--quantity', str(quantity)
            ])
            break
        
        time.sleep(60)  # Check every minute
```

## Common Patterns

### Pattern 1: Quick Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Pattern 2: Set and Forget Limit
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 4000
```

### Pattern 3: Debug Failed Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-level DEBUG
```

---

**Happy Trading!** 🚀

Remember: This is for testnet only. Always practice responsible trading.
