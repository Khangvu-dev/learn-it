try:
    age = int(input("Nhập tuổi: "))
    print("Năm sau mày", age + 1, "tuổi")
except ValueError:
    print("Phải nhập số nha!")

print("Chương trình vẫn chạy tiếp")