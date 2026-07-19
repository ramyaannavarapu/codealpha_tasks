# Stock Portfolio Tracker

print("=" * 50)
print("        STOCK PORTFOLIO TRACKER")
print("=" * 50)

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300,
    "AMZN": 200
}

portfolio = {}
total_investment = 0

# Number of different stocks
num = int(input("Enter the number of stocks you own: "))

for i in range(num):
    print(f"\nStock {i+1}")

    stock = input("Enter Stock Name (AAPL, TSLA, GOOG, MSFT, AMZN): ").upper()

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stock_prices[stock] * quantity

    portfolio[stock] = {
        "Quantity": quantity,
        "Price": stock_prices[stock],
        "Investment": investment
    }

    total_investment += investment

# Display Portfolio
print("\n")
print("=" * 50)
print("           PORTFOLIO SUMMARY")
print("=" * 50)

for stock, details in portfolio.items():
    print(f"""
Stock Name      : {stock}
Price per Share : ₹{details['Price']}
Quantity        : {details['Quantity']}
Investment      : ₹{details['Investment']}
""")

print("=" * 50)
print(f"Total Portfolio Value : ₹{total_investment}")
print("=" * 50)

# Save report to a text file
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 40 + "\n")

    for stock, details in portfolio.items():
        file.write(f"""
Stock : {stock}
Price : Rs.{details['Price']}
Quantity : {details['Quantity']}
Investment : ₹{details['Investment']}
""")

    file.write("\n")
    file.write(f"Total Portfolio Value : ₹{total_investment}")

print("\nPortfolio report saved as 'portfolio.txt'")