import random
number_correct = random.randint(1, 100)
attempts = 0
while attempts >= 0:
    number = int(input("Moi nhap so "))
    attempts = attempts + 1
    if number < number_correct:
        print("Nho qua")

    elif number > number_correct:
        print("Lon qua")
    else:
        print(f"Dung roi! Ban doan {attempts} lan ")
        break