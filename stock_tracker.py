# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

stock_name = input("Enter stock name (AAPL, TSLA, GOOG): ").upper()
quantity = int(input("Enter quantity: "))

if stock_name in stock_prices:
    total_value = stock_prices[stock_name] * quantity

    print("\nStock:", stock_name)
    print("Price per share:", stock_prices[stock_name])
    print("Quantity:", quantity)
    print("Total Investment Value:", total_value)
else:
    print("Stock not found!")