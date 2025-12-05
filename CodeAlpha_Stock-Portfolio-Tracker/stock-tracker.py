stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 130,
    "AMZN": 140
}

print("=== Stock Portfolio Tracker ===")
portfolio = {}
total = 0

n = int(input("How many stocks do you want to enter? "))

for i in range(n):
    name = input("Enter stock symbol (AAPL/TSLA/GOOG/AMZN): ").upper()
    qty = int(input("Enter quantity: "))

    if name in stock_prices:
        investment = stock_prices[name] * qty
        portfolio[name] = investment
        total += investment
    else:
        print("Unknown stock! Skipped.")

print("\n--- Investment Summary ---")
for stock, value in portfolio.items():
    print(f"{stock}: ${value}")

print("\nTotal Investment:", total)

# Save to file
with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio Summary\n")
    for stock, value in portfolio.items():
        f.write(f"{stock}: ${value}\n")
    f.write(f"\nTotal Investment: {total}\n")

print("\nSaved to portfolio.txt")
print("=== Stock Portfolio Tracker Over ===")