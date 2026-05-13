import os

# Sandbox Configuration for Settrade Open API
# Update these values with your own sandbox credentials via environment variables
APP_ID = os.getenv("SETTRADE_APP_ID")
APP_SECRET = os.getenv("SETTRADE_APP_SECRET")
ACCOUNT_NO = os.getenv("SETTRADE_ACCOUNT_NO")
BROKER_ID = os.getenv("SETTRADE_BROKER_ID")
APP_CODE = os.getenv("SETTRADE_APP_CODE")
PIN = os.getenv("SETTRADE_PIN", "000000")  # Default PIN for sandbox
