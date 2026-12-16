status = int(input("Status code:"))
if status == 200:
    print("OK, thanh cong")
elif status == 404:
    print("Khong tim thay")
elif status >= 500:
    print("Loi server, bao team backend")
else:
    print("Code khac")