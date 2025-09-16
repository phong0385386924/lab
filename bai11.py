# Bài 11
dai = float(input("Nhập chiều dài (m): "))
rong = float(input("Nhập chiều rộng (m): "))

dien_tich_m2 = dai * rong
dien_tich_acre = dien_tich_m2 / 43560

print(f"Diện tích cánh đồng: {dien_tich_acre:.2f} mẫu Anh")
