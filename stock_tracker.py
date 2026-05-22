# Stock prices dictionary

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 200
}

total = 0

print("📈 Stock Portfolio Tracker")

while True:

    stock = input("Enter stock name (or type done): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:

        quantity = int(input("Enter quantity: "))

        price = stocks[stock]

        investment = price * quantity

        total = total + investment

        print("Investment in", stock, "=", investment)

    else:
        print("Stock not found!")

print("\nTotal Investment Value =", total)

# Saving result in text file

file = open("portfolio.txt", "w")

file.write("Total Investment Value = " + str(total))

file.close()

print("Data saved in portfolio.txt")