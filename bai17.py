import math

# Bài 17: Tính chỉ số gió lạnh (WCI)

# Nhập dữ liệu từ người dùng
Ta = float(input("Nhập nhiệt độ không khí (°C): "))
V = float(input("Nhập tốc độ gió (km/h): "))

# Công thức tính WCI
WCI = 13.12 + (0.6215 * Ta) - (11.37 * (V ** 0.16)) + (0.3965 * Ta * (V ** 0.16))

# Làm tròn kết quả
WCI_rounded = round(WCI)

# Hiển thị kết quả
print(f"Chỉ số gió lạnh (WCI) ≈ {WCI_rounded}")
