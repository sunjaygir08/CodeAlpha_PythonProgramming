import csv

# Pre-defined stock prices
stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 130,
    "AMAZON": 140,
    "META": 300
}

print("=== Stock Portfolio Tracker ===")

portfolio = []
total_investment = 0
total_quantity = 0

n = int(input("How many stocks do you want to enter? "))

for i in range(n):
    print("\nAvailable Stocks:")
    for s, p in stock_prices.items():
        print(f"  {s} → ${p}")

    name = input("\nEnter stock symbol: ").upper()

    if name not in stock_prices:
        print("❌ Invalid stock symbol! Try again.")
        continue

    quantity = int(input("Enter quantity: "))
    buy_price = float(input("Enter your purchase price per share: "))

    market_price = stock_prices[name]
    investment = market_price * quantity
    profit_loss = (market_price - buy_price) * quantity

    portfolio.append({
        "Stock": name,
        "Quantity": quantity,
        "Buy Price": buy_price,
        "Market Price": market_price,
        "Investment Value": investment,
        "Profit/Loss": profit_loss
    })

    total_investment += investment
    total_quantity += quantity

print("\n=== Portfolio Summary ===")
for item in portfolio:
    print(f"""
Stock: {item['Stock']}
Quantity: {item['Quantity']}
Buy Price: ${item['Buy Price']}
Market Price: ${item['Market Price']}
Investment Value: ${item['Investment Value']}
Profit/Loss: ${item['Profit/Loss']}
-----------------------------""")

print(f"Total Shares Bought: {total_quantity}")
print(f"Total Investment Value: ${total_investment}")

# Save File Option
print("\nDo you want to save the report?")
print("1. Save as TXT")
print("2. Save as CSV")
print("3. No")
choice = input("Enter your choice: ")

if choice == "1":
    with open("portfolio_report.txt", "w") as f:
        f.write("=== Portfolio Report ===\n")
        for item in portfolio:
            f.write(
                f"{item['Stock']} | Qty: {item['Quantity']} | "
                f"Buy: {item['Buy Price']} | Market: {item['Market Price']} | "
                f"Value: {item['Investment Value']} | P/L: {item['Profit/Loss']}\n"
            )
        f.write(f"\nTotal Investment: {total_investment}\n")
    print("📄 Report saved as portfolio_report.txt")

elif choice == "2":
    with open("portfolio_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Buy Price", "Market Price", "Investment Value", "Profit/Loss"])
        for item in portfolio:
            writer.writerow([
                item['Stock'],
                item['Quantity'],
                item['Buy Price'],
                item['Market Price'],
                item['Investment Value'],
                item['Profit/Loss']
            ])
    print("📊 Report saved as portfolio_report.csv")

else:
    print("✔ No file saved.")

print("\nThank you for using the Stock Tracker!")
