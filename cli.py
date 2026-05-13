import json
from settrade_client import SettradeClient
import config


def print_menu():
    print("\n" + "=" * 50)
    print("     Settrade Trading System (Sandbox)")
    print("=" * 50)
    print("1.  View Account Balance")
    print("2.  View Portfolio")
    print("3.  Place Order (Buy/Sell)")
    print("4.  View All Orders")
    print("5.  View Specific Order")
    print("6.  Cancel Order")
    print("7.  Change Order")
    print("8.  View Trade History")
    print("9.  Get Stock Quote")
    print("10. Get Historical Candlestick Data")
    print("11. Exit")
    print("=" * 50)


def format_balance(balance):
    print("\n[Account Balance Summary]")
    print(f"Account Type : {balance['account_type']}")
    print(f"Client Type   : {balance['client_type']}")
    print(f"Can Buy/Sell  : {balance['can_buy']} / {balance['can_sell']}")
    print("-" * 40)
    for key in ['cash_balance', 'initial_cash', 'available_cash',
                'credit_limit', 'equity_balance', 'purchasing_power', 'total_assets']:
        val = balance.get(key)
        label = key.replace('_', ' ').title()
        if val is not None:
            print(f"{label:<20}: {val:,.2f} THB")
        else:
            print(f"{label:<20}: N/A")


def format_portfolio(portfolio):
    print("\n[Portfolio Holdings]")
    portfolio_list = portfolio.get('portfolioList', [])
    total = portfolio.get('totalPortfolio', {})

    if not portfolio_list:
        print("No holdings found.")
        return

    for stock in portfolio_list:
        print(f"\n• Symbol: {stock['symbol']}")
        print(f"  Volume       : {stock['currentVolume']}")
        print(f"  Avg Price    : {stock.get('averagePrice', 0):,.2f} THB" if stock.get('averagePrice') else "  Avg Price    : N/A")
        print(f"  Market Price : {stock.get('marketPrice', 0):,.2f} THB" if stock.get('marketPrice') else "  Market Price : N/A")
        print(f"  Market Value : {stock.get('marketValue', 0):,.2f} THB" if stock.get('marketValue') else "  Market Value : N/A")
        print(f"  P/L          : {stock.get('profit', 0):,.2f} THB ({stock.get('percentProfit', 0)}%)")

    print("\n[Total Portfolio]")
    print(f"  Total Market Value : {total.get('marketValue', 0):,.2f} THB")
    print(f"  Total P/L         : {total.get('profit', 0):,.2f} THB ({total.get('percentProfit', 0)}%)")


def format_orders(orders):
    print("\n[Orders]")
    if not orders:
        print("No orders found.")
        return

    for order in orders:
        print(f"\n• Order No : {order['orderNo']}")
        print(f"  Symbol    : {order['symbol']}")
        print(f"  Side      : {order['side']}")
        print(f"  Price     : {order.get('price', 0):,.2f} THB")
        print(f"  Volume    : {order['vol']} (Matched: {order['matched']}, Balance: {order['balance']})")
        print(f"  Status    : {order['showOrderStatus']} - {order['showOrderStatusMeaning']}")
        print(f"  Entry Time: {order['entryTime']}")


def format_trades(trades):
    print("\n[Trade History]")
    if not trades:
        print("No trades found.")
        return

    for trade in trades:
        print(f"\n• Trade No : {trade['tradeNo']}")
        print(f"  Symbol    : {trade['symbol']}")
        print(f"  Side      : {trade['side']}")
        print(f"  Price     : {trade.get('px', 0):,.2f} THB")
        print(f"  Quantity  : {trade['qty']}")
        print(f"  Trade Date: {trade['tradeDate']}")
        print(f"  Settlement: {trade['settlementDate']}")


def main():
    # Initialize client
    try:
        client = SettradeClient(
            app_id=config.APP_ID,
            app_secret=config.APP_SECRET,
            broker_id=config.BROKER_ID,
            app_code=config.APP_CODE,
            account_no=config.ACCOUNT_NO,
            pin=config.PIN
        )
        print("[SUCCESS] Connected to Settrade Sandbox.")
    except Exception as e:
        print(f"[ERROR] Failed to initialize client: {e}")
        return

    while True:
        print_menu()
        choice = input("Enter your choice (1-11): ").strip()

        if choice == '1':
            # View Account Balance
            try:
                balance = client.get_account_balance_summary()
                format_balance(balance)
                raw = input("\nShow full raw response? (y/n): ").strip().lower()
                if raw == 'y':
                    print(client.pretty_print(client.get_account_info()))
            except Exception as e:
                print(f"[ERROR] Failed to fetch balance: {e}")

        elif choice == '2':
            # View Portfolio
            try:
                portfolio = client.get_portfolios()
                format_portfolio(portfolio)
                raw = input("\nShow full raw response? (y/n): ").strip().lower()
                if raw == 'y':
                    print(client.pretty_print(portfolio))
            except Exception as e:
                print(f"[ERROR] Failed to fetch portfolio: {e}")

        elif choice == '3':
            # Place Order
            try:
                side_input = input("Enter side (Buy/Sell): ").strip().lower()
                side_map = {"buy": "Buy", "sell": "Sell"}
                side = side_map.get(side_input)

                if not side:
                    print("[ERROR] Invalid side. Must be Buy or Sell.")
                    continue

                symbol = input("Enter stock symbol: ").strip().upper()
                volume = int(input("Enter volume (number of shares): ").strip())
                price_type_input = input("Enter price type (Limit/ATO/ATC/MP-MTL/MP-MKT): ").strip().upper()
                # Map to correct case
                price_type_map = {
                    'LIMIT': 'Limit',
                    'ATO': 'ATO',
                    'ATC': 'ATC',
                    'MP-MTL': 'MP-MTL',
                    'MP-MKT': 'MP-MKT'
                }
                price_type = price_type_map.get(price_type_input)

                if not price_type:
                    print("[ERROR] Invalid price type. Use: Limit, ATO, ATC, MP-MTL, MP-MKT")
                    continue

                price = 0.0
                if price_type == 'Limit':
                    price = float(input("Enter price (THB): ").strip())

                validity_input = input("Enter validity (Day/FOK/IOC/Date/Cancel): ").strip().lower()
                validity_map = {
                    'day': 'Day',
                    'fok': 'FOK',
                    'ioc': 'IOC',
                    'date': 'Date',
                    'cancel': 'Cancel'
                }
                validity_type = validity_map.get(validity_input)

                if not validity_type:
                    print("[ERROR] Invalid validity type. Use: Day, FOK, IOC, Date, Cancel")
                    continue

                print(f"\nPlacing {side} order: {volume} {symbol} @ {price if price_type == 'Limit' else price_type} THB...")
                result = client.place_order(
                    side=side,
                    symbol=symbol,
                    volume=volume,
                    price=price,
                    price_type=price_type,
                    validity_type=validity_type
                )
                print("[SUCCESS] Order placed!")
                print(f"Order No : {result.get('orderNo')}")
                print(f"Status   : {result.get('showOrderStatus')}")
            except Exception as e:
                print(f"[ERROR] Failed to place order: {e}")

        elif choice == '4':
            # View All Orders
            try:
                orders = client.get_orders()
                format_orders(orders)
            except Exception as e:
                print(f"[ERROR] Failed to fetch orders: {e}")

        elif choice == '5':
            # View Specific Order
            try:
                order_no = input("Enter order number: ").strip()
                order = client.get_order(order_no)
                format_orders([order])
            except Exception as e:
                print(f"[ERROR] Failed to fetch order: {e}")

        elif choice == '6':
            # Cancel Order
            try:
                order_no = input("Enter order number to cancel: ").strip()
                confirm = input(f"Confirm cancel order {order_no}? (y/n): ").strip().lower()
                if confirm == 'y':
                    client.cancel_order(order_no)
                    print(f"[SUCCESS] Order {order_no} cancelled.")
                else:
                    print("Cancellation aborted.")
            except Exception as e:
                print(f"[ERROR] Failed to cancel order: {e}")

        elif choice == '7':
            # Change Order
            try:
                order_no = input("Enter order number to change: ").strip()
                order = client.get_order(order_no)
                print(f"\nCurrent Order: {order['symbol']} {order['side']} {order['vol']}@{order['price']}")

                new_price = input("New price (blank to keep): ").strip()
                new_volume = input("New volume (blank to keep): ").strip()

                new_price = float(new_price) if new_price else None
                new_volume = int(new_volume) if new_volume else None

                confirm = input("Confirm changes? (y/n): ").strip().lower()
                if confirm == 'y':
                    client.change_order(order_no, new_price=new_price, new_volume=new_volume)
                    print(f"[SUCCESS] Order {order_no} updated.")
                else:
                    print("Change aborted.")
            except Exception as e:
                print(f"[ERROR] Failed to change order: {e}")

        elif choice == '8':
            # View Trade History
            try:
                trades = client.get_trades()
                format_trades(trades)
            except Exception as e:
                print(f"[ERROR] Failed to fetch trades: {e}")

        elif choice == '9':
            # Get Stock Quote
            try:
                symbol = input("Enter stock symbol: ").strip().upper()
                quote = client.get_quote(symbol)
                print(f"\n[Quote: {symbol}]")
                print(f"Last Price   : {quote.get('last')}")
                print(f"High         : {quote.get('high')}")
                print(f"Low          : {quote.get('low')}")
                print(f"Change       : {quote.get('change')} ({quote.get('percentChange')}%)")
                print(f"Total Volume : {quote.get('totalVolume')}")
                print(f"Market Status: {quote.get('marketStatus')}")
            except Exception as e:
                print(f"[ERROR] Failed to fetch quote: {e}")

        elif choice == '10':
            # Get Historical Candlestick
            try:
                symbol = input("Enter stock symbol: ").strip().upper()
                interval_input = input("Interval (1m/3m/5m/15m/30m/1h/1d/1w/1M): ").strip()
                # Map to correct case (handle both 1m=1min and 1M=1month)
                interval_map = {
                    '1m': '1m', '3m': '3m', '5m': '5m', '10m': '10m',
                    '15m': '15m', '30m': '30m', '60m': '60m', '120m': '120m',
                    '240m': '240m', '1d': '1d', '1w': '1w',
                    '1h': '1h', '1M': '1M'
                }
                # Try exact match first, then try lowercase
                interval = interval_map.get(interval_input) or interval_map.get(interval_input.lower())

                if not interval:
                    print("[ERROR] Invalid interval. Use: 1m, 3m, 5m, 15m, 30m, 1h, 1d, 1w, 1M")
                    continue
                limit = input("Number of bars (default 100): ").strip() or "100"

                candlestick = client.get_candlestick(symbol, interval, limit=int(limit))
                print(f"\n[Candlestick: {symbol} ({interval})]")
                print(f"Last Sequence: {candlestick.get('lastSequence')}")
                print(f"Open : {candlestick.get('open')}")
                print(f"High : {candlestick.get('high')}")
                print(f"Low  : {candlestick.get('low')}")
                print(f"Close: {candlestick.get('close')}")
                print(f"Volume: {candlestick.get('volume')}")
            except Exception as e:
                print(f"[ERROR] Failed to fetch candlestick data: {e}")

        elif choice == '11':
            print("Exiting. Goodbye!")
            break

        else:
            print("[ERROR] Invalid choice. Please enter 1-11.")


if __name__ == "__main__":
    main()
