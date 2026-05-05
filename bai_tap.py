# 1. Tính giai thừa
def tinh_giai_thua(n):
    if n == 0: return 1
    return n * tinh_giai_thua(n-1)

# 2. Tính trung bình dãy số
def tinh_trung_binh(day_so):
    return sum(day_so) / len(day_so)

# 3. Tính lợi nhuận sau 12 tháng (100tr, lãi 1%/tháng)
von = 100000000 
lai_suat = 0.01
tong_tien = von * (1 + lai_suat)**12

print(f"Giai thừa của 5: {tinh_giai_thua(5)}")
print(f"Trung bình dãy [10, 20, 30]: {tinh_trung_binh([10, 20, 30])}")
print(f"Tiền sau 1 năm: {tong_tien:,.0f} VNĐ")