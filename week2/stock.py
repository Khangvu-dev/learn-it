stock = {"apple": 5, "milk": 0, "bread": 3, "egg": 0}
count = 0
for name, quantity in stock.items():
    if quantity == 0:
        count = count + 1
        print(f"Out of stock: {name}")
print(f"Total out of stock: {count}")