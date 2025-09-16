import math

# Nhập hai số nguyên a và b từ bàn phím
a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))

# Tính toán
tong = a + b
hieu = a - b
tich = a * b
thuong = a / b if b != 0 else "Không thể chia cho 0"
phan_du = a % b if b != 0 else "Không thể chia cho 0"
log_a = math.log10(a) if a > 0 else "Không tính được log10 với a <= 0"
mu_ab = a ** b

# Hiển thị kết quả
print(f"Tổng của {a} và {b} = {tong}")
print(f"Hiệu của {a} và {b} = {hieu}")
print(f"Tích của {a} và {b} = {tich}")
print(f"Thương của {a} chia cho {b} = {thuong}")
print(f"Phần dư của {a} chia cho {b} = {phan_du}")
print(f"log10({a}) = {log_a}")
print(f"{a}^{b} = {mu_ab}")
