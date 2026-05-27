total_revenue = 0
average_revenue = 0
count_revenue = 0
for i in range(1, 8):
    revenue = int(input(f"nhập doanh thu của ngày thứ {i}: "))
    total_revenue += revenue
    if revenue >= 5000000:
        count_revenue += 1
    
average_revenue = total_revenue // 7

print("----------BÁO CÁO DOANH THU TUẦN RIKKIE STORE----------")
print(f"Tôrng doanh thu cả tuần: {total_revenue}")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue}")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5000000 VND): {count_revenue} ngày")