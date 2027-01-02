stock = {"apple": 5, "banana": 0, "mango": 3}
for name, quantity in stock.items():
    if quantity == 0:
        print(f"{name}: Out of stock")
    else :
        print(f"{name}: {quantity}")

