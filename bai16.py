import math

# Bài 16: Vận tốc của vật khi chạm đất

# Nhập chiều cao (m)
h = float(input("Nhập chiều cao (m): "))

# Gia tốc trọng trường
g = 9.8

# Tính vận tốc cuối cùng (v0 = 0)
vf = math.sqrt(2 * g * h)

# In kết quả
print(f"Vận tốc của vật khi chạm đất: {vf:.2f} m/s")
