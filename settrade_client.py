import json
from settrade_v2 import Investor


class SettradeClient:
    def __init__(self, app_id, app_secret, broker_id, app_code, account_no, pin):
        self.app_id = app_id
        self.app_secret = app_secret
        self.broker_id = broker_id
        self.app_code = app_code
        self.account_no = account_no
        self.pin = pin

        # Initialize Investor session
        self.investor = Investor(
            app_id=self.app_id,
            app_secret=self.app_secret,
            broker_id=self.broker_id,
            app_code=self.app_code,
            is_auto_queue=False
        )

        # Initialize Equity object for trading
        self.equity = self.investor.Equity(account_no=self.account_no)

        # Initialize Market Data object
        self.market_data = self.investor.MarketData()

    def get_account_info(self):
        """Fetch and return full account information."""
        return self.equity.get_account_info()

    def get_account_balance_summary(self):
        """Return a formatted summary of key account balance fields."""
        account_info = self.get_account_info()
        return {
            'account_type': account_info.get('accountType'),
            'client_type': account_info.get('clientType'),
            'can_buy': account_info.get('canBuy'),
            'can_sell': account_info.get('canSell'),
            'cash_balance': account_info.get('cashBalance') or account_info.get('actualCashBalance'),
            'available_cash': account_info.get('lineAvailable') or account_info.get('availableCashBalance'),
            'equity_balance': account_info.get('equityBalance'),
            'purchasing_power': account_info.get('purchasingPower'),
            'total_assets': account_info.get('asset'),
            'credit_limit': account_info.get('creditLimit'),
            'initial_cash': account_info.get('initialCashBalance')
        }

    def get_portfolios(self):
        """Fetch and return portfolio information."""
        return self.equity.get_portfolios()

    def get_orders(self):
        """Fetch and return all orders."""
        return self.equity.get_orders()

    def get_order(self, order_no):
        """Fetch a specific order by order number."""
        return self.equity.get_order(order_no=order_no)

    def get_trades(self):
        """Fetch and return trade history."""
        return self.equity.get_trades()

    def place_order(self, side, symbol, volume, price, price_type='Limit',
                   validity_type='Day', trustee_id_type='Local', qty_open=0,
                   bypass_warning=False, valid_till_date=None):
        """Place a new buy or sell order."""
        return self.equity.place_order(
            pin=self.pin,
            side=side,
            symbol=symbol,
            trustee_id_type=trustee_id_type,
            volume=volume,
            qty_open=qty_open,
            price=price,
            price_type=price_type,
            validity_type=validity_type,
            bypass_warning=bypass_warning,
            valid_till_date=valid_till_date
        )

    def cancel_order(self, order_no):
        """Cancel an existing order."""
        return self.equity.cancel_order(order_no=order_no, pin=self.pin)

    def change_order(self, order_no, new_price=None, new_volume=None,
                     new_trustee_id_type=None, new_iceberg_volume=None,
                     bypass_warning=False):
        """Change an existing order's price, volume, or trustee type."""
        return self.equity.change_order(
            pin=self.pin,
            order_no=order_no,
            new_trustee_id_type=new_trustee_id_type,
            new_price=new_price,
            new_volume=new_volume,
            bypass_warning=bypass_warning,
            new_iceberg_volume=new_iceberg_volume
        )

    def get_quote(self, symbol):
        """Fetch real-time quote for a symbol."""
        return self.market_data.get_quote_symbol(symbol)

    def get_candlestick(self, symbol, interval, limit=100, start=None,
                        end=None, normalized=True):
        """Fetch historical candlestick data for a symbol."""
        return self.market_data.get_candlestick(
            symbol=symbol,
            interval=interval,
            limit=limit,
            start=start,
            end=end,
            normalized=normalized
        )

    def pretty_print(self, data):
        """Pretty print JSON data."""
        return json.dumps(data, indent=2, default=str)
