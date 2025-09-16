# Bài 15: Năng lượng Q cần để thay đổi nhiệt độ

# Nhập dữ liệu từ người dùng
M = float(input("Nhập khối lượng nước (gram): "))
delta_T = float(input("Nhập sự thay đổi nhiệt độ (°C): "))

# Nhiệt dung riêng của nước (J/g°C)
C = 4.186

# Công thức tính năng lượng
Q = M * C * delta_T  # Joules

# Đổi sang kWh
Q_kWh = Q * 2.777e-7

# Tính chi phí (8.9 cent/kWh)
cost = Q_kWh * 8.9

# In kết quả
print(f"Năng lượng cần thiết: {Q:.2f} Joules")
print(f"Tương đương: {Q_kWh:.8f} kWh")
print(f"Chi phí: {cost:.4f} cent")
