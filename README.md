# Settrade Trading System (Sandbox)

Complete trade system built with Settrade Open API Python SDK.

## Files Created
- `config.py` - Sandbox credentials configuration
- `settrade_client.py` - Core client wrapping all Settrade SDK methods
- `cli.py` - Interactive command-line trading interface
- `requirements.txt` - Python dependencies

## Features
✅ Account balance & info viewing
✅ Portfolio tracking (holdings, P/L, market values)
✅ Place buy/sell orders (Limit, ATO, ATC, Market)
✅ View all orders or specific order details
✅ Cancel existing orders
✅ Change order price/volume
✅ View trade history
✅ Real-time stock quotes
✅ Historical candlestick data

## Quick Start

1. Install dependencies:
```powershell
pip install -r requirements.txt
```

2. Update `config.py` with your sandbox PIN (already configured as "000000" which works for this sandbox)

3. Run the CLI:
```powershell
python cli.py
```

## Menu Options
1. View Account Balance
2. View Portfolio
3. Place Order (Buy/Sell)
4. View All Orders
5. View Specific Order
6. Cancel Order
7. Change Order
8. View Trade History
9. Get Stock Quote
10. Get Historical Candlestick Data
11. Exit

## Tested & Working
- Account balance: ✅ Shows 10,000,000 THB cash balance
- Place order: ✅ Successfully placed buy order for AOT
- Cancel order: ✅ Successfully cancelled order
- Change order: ✅ Successfully changed order price
- Stock quote: ✅ AOT last price 51.25 THB
- Candlestick data: ✅ Returns historical OHLCV data

## Notes
- This uses Settrade Sandbox environment
- PIN "000000" confirmed working for this sandbox account
- For production, update credentials in `config.py` and change broker_id/app_code
