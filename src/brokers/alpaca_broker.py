import os
from dotenv import load_dotenv
from alpaca.trading.client import TradingClient

load_dotenv()

client = TradingClient(
    os.environ["ALPACA_API_KEY"],
    os.environ["ALPACA_SECRET_KEY"],
    paper=True
)

account = client.get_account()
config = client.get_account_configurations()

print("Status:", account.status)
print("Equity:", account.equity)
print("Buying power:", account.buying_power)
print("Margin multiplier:", account.multiplier)
print("Shorting enabled:", account.shorting_enabled)
print("Trading blocked:", account.trading_blocked)
print("No shorting:", config.no_shorting)
print("Max margin:", config.max_margin_multiplier)
