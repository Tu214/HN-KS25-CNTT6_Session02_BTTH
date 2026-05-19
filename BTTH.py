# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# - Input: patient_name (str), birth_year (int), sick_days (int), 
#   body_temp (float), baseline_cost (float).
# - Output: Phiếu kết quả tổng hợp nếu dữ liệu hợp lệ; ngược lại in thông báo lỗi và dừng.
# - Giải pháp: 
#   + Dùng mốc cố định 2026 để tính tuổi chính xác.
#   + Áp dụng Guard Clauses kiểm tra toàn bộ bẫy dữ liệu ở cửa ngõ.
#   + Cấu trúc `if-elif-else` đa nhánh cho tình trạng sức khỏe.
#   + Cấu trúc `Nested If` cho mức độ ưu tiên và toán tử 3 ngôi (Ternary) cho mức chi phí.


# (2) TRIỂN KHAI SOURCE CODE PYTHON
CURRENT_YEAR = 2026

# 1. Nhập thông tin bệnh nhân
patient_name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
body_temp = float(input("Nhập nhiệt độ cơ thể (°C): "))
baseline_cost = float(input("Nhập chi phí khám: "))

# 2. Kiểm tra dữ liệu hợp lệ (Guard Clause)
if (patient_name == "" or 
    not (1900 <= birth_year <= CURRENT_YEAR) or 
    sick_days < 0 or 
    not (30.0 <= body_temp <= 45.0) or 
    baseline_cost <= 0):
    
    # Thông báo lỗi tương ứng với từng điều kiện vi phạm (Ví dụ minh họa theo ảnh mẫu)
    if patient_name == "":
        print("Tên không hợp lệ")
    elif not (1900 <= birth_year <= CURRENT_YEAR):
        print("Năm sinh không hợp lệ")
    elif sick_days < 0:
        print("Số ngày bị bệnh không hợp lệ")
    elif not (30.0 <= body_temp <= 45.0):
        print("Nhiệt độ không hợp lệ")
    else:
        print("Chi phí khám không hợp lệ")
    exit()

# 3. Tính toán thông tin
age = CURRENT_YEAR - birth_year
extra_fee = baseline_cost * 0.10
total_cost = baseline_cost + extra_fee

# 4. Phân loại tình trạng sức khỏe
if body_temp > 38.0 and sick_days > 3:
    status = "Nguy hiểm"
elif body_temp > 38.0:
    status = "Sốt cao"
elif body_temp > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"

# 5. Đánh giá mức độ ưu tiên (Nested If)
if status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

# 6. Đánh giá mức chi phí (Toán tử ba ngôi )
cost_level = "Cao" if total_cost > 500000 else "Thấp"

# 7. Hiển thị kết quả mong muốn
print("\n--- KẾT QUẢ ---")
print(f"Tên: {patient_name}")
print(f"Tuổi: {age}")
print(f"Nhiệt độ: {body_temp} độ C")
print(f"Số ngày bệnh: {sick_days}")
print(f"Tình trạng: {status}")
print(f"Mức độ ưu tiên: {priority}")
print(f"Tổng chi phí: {total_cost} VND")
print(f"Mức chi phí: {cost_level}")