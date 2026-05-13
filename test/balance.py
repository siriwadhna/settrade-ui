from settrade_v2 import Investor
import json

# --- SANDBOX CONFIG ---
APP_ID = "zg06sXSKtZCQrasi"
APP_SECRET = "AOMZXXrsqOopjDm45fAIIMWaFRaonAtBCsCR4jm2QcIH"
ACCOUNT_NO = "oddie-E"
BROKER_ID = "SANDBOX"
APP_CODE = "SANDBOX"
# ------------------------

def safe_format(value):
    """Safely format financial values, handling None gracefully."""
    if value is None:
        return "N/A"
    return f"{value:,.2f}"

def main():
    try:
        # 1. Initialize Investor session
        investor = Investor(
            app_id=APP_ID,
            app_secret=APP_SECRET,
            broker_id=BROKER_ID,
            app_code=APP_CODE,
            is_auto_queue=False
        )

        # 2. Build Equity object
        equity = investor.Equity(account_no=ACCOUNT_NO)

        # 3. Query account info
        account_info = equity.get_account_info()

        print("[SUCCESS] Successfully fetched account info!")
        print("-" * 45)
        print(f"Account Type          : {account_info.get('accountType')}")
        print(f"Client Type           : {account_info.get('clientType')}")
        print(f"Can Buy / Sell        : {account_info.get('canBuy')} / {account_info.get('canSell')}")
        print("-" * 45)

        # 🔍 Dynamically extract & format all balance-related keys
        # This covers both SANDBOX (cashBalance) and PRODUCTION (actualCashBalance) structures
        balance_keys = [
            'cashBalance', 'initialCashBalance', 'actualCashBalance',
            'lineAvailable', 'initialLineAvailable', 'availableCashBalance',
            'creditLimit', 'initialCreditLimit', 'equityBalance', 'purchasingPower'
        ]

        print("[INFO] Balance Information:")
        for key in balance_keys:
            val = account_info.get(key)
            if val is not None:
                label = key.replace("Initial", "Initial ").replace("Available", "Available ")
                print(f"  {label:<25}: {safe_format(val)} THB")

        print("-" * 45)
        print("\n[INFO] Full Raw API Response:")
        print(json.dumps(account_info, indent=2, default=str))

    except Exception as e:
        print(f"[ERROR] API Request Failed: {e}")

if __name__ == "__main__":
    main()