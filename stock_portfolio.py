stocks = {
    "AAPL": 10,
    "TSLA": 5,
    "GOOGL": 3,
    "MSFT": 8
}

prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420
}

total_value = 0

print("=== Stock Portfolio Tracker ===")

for stock, quantity in stocks.items():
    value = quantity * prices[stock]
    total_value += value

    print(f"{stock}: {quantity} shares × ${prices[stock]} = ${value}")

print("------------------------------")
print(f"Total Portfolio Value: ${total_value}")