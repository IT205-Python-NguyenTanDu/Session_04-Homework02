total_revenue = 0
count = 0
for day in range(1,8):
    daily_revenue = float(input(f"Nhập doanh thu ngày {day} "))
    total_revenue += daily_revenue
    if daily_revenue >= 5000000:
        count += 1

avg_revenue = total_revenue /7
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tôngr doanh thu cả tuần: ",total_revenue,"VND")
print(f"Doanh thu trung bình mỗi ngày: {avg_revenue:.2f} VND")
print("Số ngày đạt doanh thu mục tiêu (>=5000000 VND): ",count,"ngày")
