# 🚀 Quick Setup Guide

Follow these steps to get the Binance Futures Trading Bot running in minutes.

## Step 1: Get Testnet Credentials

1. **Visit Binance Futures Testnet**
   - Go to: https://testnet.binancefuture.com/
   - Click "Register" if you don't have an account

2. **Login to Your Account**
   - Use your email and password

3. **Generate API Keys**
   - Navigate to your account settings
   - Find "API Management" section
   - Click "Create API Key"
   - Save both:
     - API Key (starts with letters/numbers)
     - Secret Key (longer alphanumeric string)
   - ⚠️ **IMPORTANT**: Save these securely - you won't see the Secret Key again!

4. **Get Test Funds** (if needed)
   - Some testnet accounts come with test USDT
   - If not, look for a "Get Test Funds" or "Faucet" option

## Step 2: Install Dependencies

### Option A: Using pip
```bash
pip install -r requirements.txt
```

### Option B: Manual installation
```bash
pip install requests urllib3
```

### Verify Installation
```bash
python -c "import requests; print('✅ Dependencies installed successfully')"
```

## Step 3: Configure Credentials

### Linux/macOS

Open terminal and run:
```bash
export BINANCE_API_KEY="paste_your_api_key_here"
export BINANCE_API_SECRET="paste_your_secret_key_here"
```

To make permanent, add to `~/.bashrc` or `~/.zshrc`:
```bash
echo 'export BINANCE_API_KEY="your_api_key"' >> ~/.bashrc
echo 'export BINANCE_API_SECRET="your_secret_key"' >> ~/.bashrc
source ~/.bashrc
```

### Windows (Command Prompt)

```cmd
set BINANCE_API_KEY=paste_your_api_key_here
set BINANCE_API_SECRET=paste_your_secret_key_here
```

### Windows (PowerShell)

```powershell
$env:BINANCE_API_KEY="paste_your_api_key_here"
$env:BINANCE_API_SECRET="paste_your_secret_key_here"
```

### Verify Credentials Are Set

```bash
# Linux/macOS
echo $BINANCE_API_KEY

# Windows Command Prompt
echo %BINANCE_API_KEY%

# Windows PowerShell
echo $env:BINANCE_API_KEY
```

You should see your API key printed. If empty, credentials are not set.

## Step 4: Run Validation Tests

Test that everything is working:

```bash
cd trading_bot
python test_bot.py
```

You should see all tests pass with ✅ marks.

## Step 5: Place Your First Order

### Test with a Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Expected Output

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
  ...

============================================================
✅ SUCCESS: Order placed successfully!
============================================================
```

## Step 6: Check Logs

View the log file to see detailed execution:

```bash
cat bot.log
# or on Windows
type bot.log
```

## Step 7: Try More Examples

### Market Sell Order
```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

### Limit Buy Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
```

### Limit Sell Order
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
```

## Troubleshooting

### "API credentials not found"
- **Problem**: Environment variables not set
- **Solution**: Set BINANCE_API_KEY and BINANCE_API_SECRET (see Step 3)

### "API error [-2014]: API-key format invalid"
- **Problem**: Wrong API key or from wrong network
- **Solution**: Make sure you're using Testnet API keys from testnet.binancefuture.com

### "Module not found"
- **Problem**: Dependencies not installed or wrong directory
- **Solution**: 
  - Install dependencies: `pip install -r requirements.txt`
  - Run from trading_bot directory: `cd trading_bot`

### "Connection timeout"
- **Problem**: Network issue
- **Solution**: Check internet connection and try again

### "Precision is over the maximum"
- **Problem**: Quantity has too many decimal places
- **Solution**: Reduce decimal places (e.g., 0.001 instead of 0.0001234)

## Next Steps

1. ✅ Orders working? Great!
2. 📊 Check your orders in the Binance Testnet dashboard
3. 📝 Review logs to understand what happened
4. 🔄 Try different order types and symbols
5. 🛡️ Read the security best practices in README.md

## Need Help?

- Check `bot.log` for detailed error messages
- Enable debug logging: `--log-level DEBUG`
- Review the full README.md for more information
- Verify your testnet account has sufficient balance

---

**Ready to trade!** 🎉

Remember: This is TESTNET only. Do not use real API keys or real funds.
