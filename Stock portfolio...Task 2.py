stock_prices = {
    "AAPL": 180,
    "HNDA": 250,
    "GOOGL": 150,
    "AMZN": 190,
    "MSFT": 420
}

portfolio = {}
total_investment = 0
print("===== STOCK PORTFOLIO TRACKER =====")
n = int(input("Enter the number of stocks: "))
for i in range(n):
    name = input("\nEnter stock name: ").upper()
    if name in stock_prices:
        quantity = int(input("Enter quantity: "))
        portfolio[name] = quantity
        investment = stock_prices[name]*quantity
        total_investment += investment
        print("Stock added successfully!")
    else:
        print("Stock not available!")
print("\n===== YOUR PORTFOLIO =====")

for name in portfolio:
    print("Stock:", name)
    print("Price:", stock_prices[name])
    print("Quantity:", portfolio[name])
    print("Investment:", stock_prices[name] * portfolio[name])

print("\nTotal Investment Value:", total_investment)
file = open("portfolio.txt", "w")

file.write("STOCK PORTFOLIO TRACKER\n")

for name in portfolio:
    file.write("\nStock: " + name)
    file.write("\nPrice: " + str(stock_prices[name]))
    file.write("\nQuantity: " + str(portfolio[name]))
    file.write("\nInvestment: " + str(stock_prices[name] * portfolio[name]))

file.write("\n\nTotal Investment Value: " + str(total_investment))

file.close()

print("\nPortfolio saved successfully!")
