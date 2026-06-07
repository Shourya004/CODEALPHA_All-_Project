def save_to_txt(p, s_prices):
    t_investment = 0

    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Summary\n")
        file.write("-" * 40 + "\n")

        for s, q in p.items():
            v = q * s_prices[stock]
            t_investment += v

            file.write(
                f"{s} | Qty: {q} | "
                f"Price: Rs.{s_prices[s]} | "
                f"Value: Rs.{v}\n"
            )

        file.write("-" * 40 + "\n")
        file.write(f"Total Investment Value: Rs.{t_investment}\n")

    print("Portfolio saved to portfolio.txt")

# Predefined stock prices
stock_prices = {
    "TCS": 3500,
    "INFY": 1500,
    "RELIANCE": 2800,
    "HDFCBANK": 1700,
    "ITC": 450
}

portfolio = {}

while True:
    print("\n--- Stock Tracker ---")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        stock = input("Enter stock name: ").upper()

        if stock in stock_prices:
            quantity = int(input("Enter quantity: "))
            portfolio[stock] = portfolio.get(stock, 0) + quantity
            print("Stock added successfully!")
        else:
            print("Stock not available!")

    elif choice == "2":
        total_investment = 0

        print("\nPortfolio Summary")
        print("-" * 40)

        for stock, quantity in portfolio.items():
            value = quantity * stock_prices[stock]
            total_investment += value

            print(
                f"{stock} | Qty: {quantity} | "
                f"Price: Rs.{stock_prices[stock]} | "
                f"Value: Rs.{value}"
            )

        print("-" * 40)
        print(f"Total Investment Value: ₹{total_investment}")

    elif choice == "3":
        print("Thank You!")
        save_to_txt(portfolio,stock_prices)
        break

    else:
        print("Invalid Choice!")

