correct_password = "python123"
attempt = 0
while attempt < 3:
    password = input("Nhap mat khau: ")
    attempt = attempt + 1
    if password == correct_password:
        print("Dang nhap thanh cong")
        break

if password != correct_password:
    print("Khoa tai khoan")