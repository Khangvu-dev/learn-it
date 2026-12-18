prices = {"apple": 20000, "milk": 15000, "bread": 10000}
total = 0
for name, price in prices.items():
    total = total + price
    print(f"{name}: {price}")
print(f"Total: {total}")