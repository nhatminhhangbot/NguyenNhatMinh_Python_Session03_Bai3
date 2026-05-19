# Hệ thống chạy tự động đúng 3 lần cho 3 nhân viên
for i in range(1, 4):
    # Yêu cầu HR nhập thông tin cho từng nhân viên
    emp_id = input(f"Nhập mã nhân viên {i}: ")
    full_name = input(f"Nhập họ và tên nhân viên {i}: ")
    dept = input(f"Nhập phòng ban của nhân viên {i}: ")

    # Kiểm tra bẫy dữ liệu (mã nhân viên và họ tên không được để trống)
    if emp_id.strip() == "" or full_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    else:
        # In phiếu hồ sơ nếu dữ liệu hợp lệ
        print("--- PHIẾU HỒ SƠ NHÂN VIÊN ĐIỆN TỬ ---")
        print("Mã nhân viên:", emp_id)
        print("Họ và tên:", full_name)
        print("Phòng ban:", dept)

print("Đã hoàn thành nhập thông tin cho 3 nhân viên.")