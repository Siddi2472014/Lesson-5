#Accepting input from user that is checking whether sales are a profit or loss
cost_price=float(input("Please enter the cost of the product:"))
sale_price=float(input("Please enter the selling price of the product:"))
if cost_price>sale_price:
    print("Unfotunately, that is a loss for you.")
else:
    print("Congratulations, that is a profit for you!")