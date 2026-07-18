# --- Stock Price Dictionary ---
stock_prices = {
    "TCS"        : 3850,
    "RELIANCE"   : 2950,
    "INFOSYS"    : 1475,
    "WIPRO"      : 480,
    "HDFC"       : 1650,
    "ICICIBANK"  : 1050,
    "BAJFINANCE" : 7200,
    "ADANIENT"   : 2400
}

print("===== Welcome to Stock Portfolio Tracker =====")
print("Available stocks you can add:")
print()
for stock in stock_prices:
    print(f"  {stock.ljust(12)}→  ₹{stock_prices[stock]}")
print()
# --- Portfolio Dictionary ---
portfolio = {}

# --- Input Loop ---
while True:
    stock_name = input("Enter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print(f"  ⚠️  '{stock_name}' not found! Please choose from the list above.")
        continue

    quantity = input(f"Enter quantity of {stock_name} shares: ")

    if not quantity.isdigit():
        print("  ⚠️  Please enter a valid number!")
        continue

    quantity = int(quantity)
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    print(f"  ✅ Added {quantity} shares of {stock_name} to your portfolio!")
    print()
    # --- Portfolio Display ---
print()
print("=" * 45)
print("           YOUR PORTFOLIO SUMMARY")
print("=" * 45)

total_investment = 0

for stock_name in portfolio:
    quantity = portfolio[stock_name]
    price = stock_prices[stock_name]
    value = quantity * price
    total_investment += value
    print(f"  {stock_name.ljust(12)}→  {str(quantity).ljust(6)} x  ₹{str(price).ljust(8)}=  ₹{value}")

print("=" * 45)
print(f"  {'TOTAL INVESTMENT'.ljust(30)}₹{total_investment}")
print("=" * 45)

# --- Save to File ---
print()
save = input("Do you want to save your portfolio? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_result.txt", "w", encoding="utf-8") as file:
        file.write("=" * 45 + "\n")
        file.write("       YOUR PORTFOLIO SUMMARY\n")
        file.write("=" * 45 + "\n")
        for stock_name in portfolio:
            quantity = portfolio[stock_name]
            price = stock_prices[stock_name]
            value = quantity * price
            file.write(f"  {stock_name.ljust(12)}→  {str(quantity).ljust(6)} x  ₹{str(price).ljust(8)}=  ₹{value}\n")
        file.write("=" * 45 + "\n")
        file.write(f"  TOTAL INVESTMENT  →  ₹{total_investment}\n")
        file.write("=" * 45 + "\n")
    print("  ✅ Portfolio saved to 'portfolio_result.txt'!")
else:
    print("  Portfolio not saved. Goodbye! 👋")