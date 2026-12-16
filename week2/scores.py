scores = [8, 6.5, 9, 7]
total = 0
for score in scores:
    total = total + score
average = total / len(scores)
print(f"Tong: {total}, Trung binh: {round(average, 2)}")