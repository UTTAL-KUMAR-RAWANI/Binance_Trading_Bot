# ⚡ Quick Reference Guide

One-page reference for the Binance Futures Trading Bot.

## 🔧 Setup (One-Time)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API credentials
export BINANCE_API_KEY="your_testnet_api_key"
export BINANCE_API_SECRET="your_testnet_secret_key"

# 3. Test installation
python test_bot.py
```

## 📝 Command Syntax

```bash
python cli.py --symbol SYMBOL --side SIDE --type TYPE --quantity QTY [--price PRICE]
```

## 🎯 Required Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--symbol` | Trading pair | BTCUSDT, ETHUSDT |
| `--side` | Order side | BUY, SELL |
| `--type` | Order type | MARKET, LIMIT |
| `--quantity` | Amount to trade | 0.001, 0.01, 1 |

## 🔄 Optional Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--price` | Limit order price (required for LIMIT) | None |
| `--log-level` | Logging verbosity | INFO |
| `--log-file` | Log file path | bot.log |

## 💡 Quick Commands

### Market Orders (Execute Immediately)
```bash
# Buy BTC at market
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Sell ETH at market
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

### Limit Orders (Execute at Specific Price)
```bash
# Buy BTC at $95,000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000

# Sell ETH at $3,500
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
```

## 🔍 Common Symbols

| Symbol | Description | Min Quantity Example |
|--------|-------------|---------------------|
| BTCUSDT | Bitcoin | 0.001 |
| ETHUSDT | Ethereum | 0.01 |
| BNBUSDT | Binance Coin | 0.1 |
| SOLUSDT | Solana | 1 |
| ADAUSDT | Cardano | 10 |

## 🐛 Debug Commands

### Enable Debug Logging
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-level DEBUG
```

### Custom Log File
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-file debug.log
```

### View Logs
```bash
# Linux/Mac
tail -f bot.log

# Windows
Get-Content bot.log -Wait -Tail 50
```

## ❌ Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `API credentials not found` | ENV vars not set | Export BINANCE_API_KEY and SECRET |
| `Price is required for LIMIT orders` | Missing --price | Add --price parameter |
| `Quantity must be greater than 0` | Negative/zero quantity | Use positive number |
| `Invalid side` | Wrong side value | Use BUY or SELL |
| `Precision is over maximum` | Too many decimals | Round to fewer decimals |

## 📊 Output Format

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

============================================================
✅ SUCCESS: Order placed successfully!
============================================================
```

## 🔐 Security Checklist

- [ ] Using testnet credentials only
- [ ] API keys set as environment variables
- [ ] Never committed .env file to git
- [ ] Log files in .gitignore
- [ ] Started with small quantities
- [ ] Tested thoroughly before real trading

## 📁 File Locations

```
trading_bot/
├── bot/              # Source code
├── cli.py            # Run this to trade
├── bot.log           # Execution logs
├── README.md         # Full documentation
├── SETUP_GUIDE.md    # Setup instructions
├── EXAMPLES.md       # Usage examples
└── requirements.txt  # Dependencies
```

## 🚀 Typical Workflow

```bash
# 1. Set credentials (once per session)
export BINANCE_API_KEY="..."
export BINANCE_API_SECRET="..."

# 2. Place an order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# 3. Check logs
tail bot.log

# 4. Verify in Binance dashboard
# Visit: https://testnet.binancefuture.com/
```

## 🆘 Get Help

```bash
# Show help
python cli.py --help

# Run tests
python test_bot.py

# Check version
python -c "from bot import __version__; print(__version__)"
```

## 📞 Resources

- **Testnet**: https://testnet.binancefuture.com/
- **API Docs**: https://binance-docs.github.io/apidocs/futures/en/
- **Full README**: See README.md
- **Setup Guide**: See SETUP_GUIDE.md
- **Examples**: See EXAMPLES.md

---

**Keep this guide handy for quick reference!** 📌
