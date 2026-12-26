def la_so_nguyen_to(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

try:
    n = int(input("Nhap mot so nguyen: "))
    if la_so_nguyen_to(n):
        print(f"{n} la so nguyen to.")
    else:
        print(f"{n} khong phai la so nguyen to.")
except ValueError:
    print("Vui long nhap dung mot so nguyen.")
   
