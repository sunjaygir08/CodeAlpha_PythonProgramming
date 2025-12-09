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

# Track overall profit and loss for the summary
total_profit = 0
total_loss = 0

n = int(input("How many stocks do you want to enter? "))

for i in range(n):
    print("\nAvailable Stocks:")
    for s, p in stock_prices.items():
        print(f"  {s} → ${p}")

    name = input("\nEnter stock symbol: ").upper()

    if name not in stock_prices:
        print("❌ Invalid stock symbol! Try again.")
        continue

    # Input validation moved inside the loop for resilience
    try:
        quantity = int(input("Enter quantity: "))
        buy_price = float(input("Enter your purchase price per share: "))
    except ValueError:
        print("❌ Invalid quantity or price entered. Skipping this entry.")
        continue

    market_price = stock_prices[name]
    investment = market_price * quantity
    
    # --- MODIFIED CALCULATION START ---
    
    # Calculate the total gain/loss
    total_gain_loss = (market_price - buy_price) * quantity
    
    # Determine Profit (non-negative) and Loss (non-positive) separately
    profit = total_gain_loss if total_gain_loss > 0 else 0
    loss = total_gain_loss if total_gain_loss < 0 else 0 # Loss remains negative
    
    portfolio.append({
        "Stock": name,
        "Quantity": quantity,
        "Buy Price": buy_price,
        "Market Price": market_price,
        "Investment Value": investment,
        # Storing Profit and Loss separately
        "Profit": profit, 
        "Loss": loss 
    })
    
    # Update portfolio totals
    total_investment += investment
    total_quantity += quantity
    total_profit += profit
    total_loss += loss # total_loss accumulates the negative values

# --- SUMMARY PRINTING UPDATED ---

print("\n=== Portfolio Summary ===")
for item in portfolio:
    # Use abs() for printing the Loss to show it as a positive number in the summary
    loss_display = abs(item['Loss']) 
    
    print(f"""
Stock: {item['Stock']}
Quantity: {item['Quantity']}
Buy Price: ${item['Buy Price']:.2f}
Market Price: ${item['Market Price']:.2f}
Investment Value: ${item['Investment Value']:.2f}
Profit: ${item['Profit']:.2f}
Loss: ${loss_display:.2f}
-----------------------------""")

print(f"Total Shares Bought: {total_quantity}")
print(f"Total Investment Value: ${total_investment:.2f}")
print(f"Overall Total Profit: ${total_profit:.2f}")
print(f"Overall Total Loss: ${abs(total_loss):.2f}") # Display overall loss as positive

# Save File Option
print("\nDo you want to save the report?")
print("1. Save as TXT")
print("2. Save as CSV")
print("3. No")
choice = input("Enter your choice: ")

# --- TXT FILE SAVING UPDATED ---
if choice == "1":
    with open("portfolio_report.txt", "w") as f:
        f.write("=== Portfolio Report ===\n")
        f.write(f"Total Investment Value: ${total_investment:.2f}\n")
        f.write(f"Overall Net P/L: ${total_profit + total_loss:.2f}\n\n")
        
        for item in portfolio:
            loss_display = abs(item['Loss'])
            f.write(
                f"{item['Stock']} | Qty: {item['Quantity']} | "
                f"Buy: {item['Buy Price']:.2f} | Market: {item['Market Price']:.2f} | "
                f"Value: {item['Investment Value']:.2f} | Profit: {item['Profit']:.2f} | Loss: {loss_display:.2f}\n"
            )
        f.write(f"\nTotal Investment: {total_investment:.2f}\n")
    print("📄 Report saved as portfolio_report.txt")

# --- CSV FILE SAVING UPDATED ---
elif choice == "2":
    with open("portfolio_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        # Updated header row
        writer.writerow(["Stock", "Quantity", "Buy Price", "Market Price", "Investment Value", "Profit", "Loss"]) 
        for item in portfolio:
            # Use abs() for CSV loss column to show a positive value
            loss_display = abs(item['Loss'])
            writer.writerow([
                item['Stock'],
                item['Quantity'],
                item['Buy Price'],
                item['Market Price'],
                item['Investment Value'],
                item['Profit'],
                loss_display 
            ])
    print("📊 Report saved as portfolio_report.csv")

else:
    print("✔ No file saved.")

print("\nThank you for using the Stock Tracker!")
