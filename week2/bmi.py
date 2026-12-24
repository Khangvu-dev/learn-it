def calculate_bmi(weight, height):
    bmi = round(weight / height ** 2, 2)
    return bmi
try:
    weight = float(input("Weight (kg): "))
    height = float(input("Height (m): "))
    result = calculate_bmi(weight, height)
    print(f"Your BMI: {result}")
    if result < 18.5:
        print("Underweight")
    elif result < 25:
        print("Normal")
    else:
        print("Overweight")


except ValueError:
    print("Phải nhập số!")
except ZeroDivisionError:
    print("Không chia cho 0 được!")