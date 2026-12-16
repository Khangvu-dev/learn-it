weight = float(input("Nhap can nang (kg): "))
height = float(input("Nhap chieu cao (m): "))
bmi = round((weight) / (height) ** 2, 2) 
print(f"Chi so BMI cua ban la {bmi}")
if bmi < 18.5:
    print("Gay")
elif bmi < 25:
    print("Binh thuong")
elif bmi < 30:
    print("Thua can")
else:
    print("Beo phi")