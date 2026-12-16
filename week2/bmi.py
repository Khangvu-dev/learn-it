weight = float(input("Nhap can nang (kg): "))
height = float(input("Nhap chieu cao (m): "))
bmi = round((weight) / (height) ** 2, 2) 
print(f"Chi so BMI cua ban la {bmi}!")