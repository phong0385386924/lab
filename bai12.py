
tien_bua_an = float(input("Nhập chi phí bữa ăn: "))

tien_boa = tien_bua_an * 0.18
thue = tien_bua_an * 0.05
tong = tien_bua_an + tien_boa + thue

print(f"Tiền bữa ăn: {tien_bua_an:.2f}")
print(f"Tiền boa: {tien_boa:.2f}")
print(f"Thuế: {thue:.2f}")
print(f"Tổng cộng: {tong:.2f}")
