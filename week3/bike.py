class Motorbike:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        return f"{self.color} {self.brand}"

    def repaint(self, new_color):
        self.color = new_color

bike1 = Motorbike("Honda", "red")
bike2 = Motorbike("Yamaha", "black")

print(bike1.color)
print(bike2.brand)
print(bike1.describe())
print(bike2.describe())
bike1.repaint("blue")
print(bike1.describe())
print(bike2.describe())