# input: mã nhân viên, họ tên, phòng ban
# output: 
    # nếu hợp lệ in phiếu hồ sơ, thông tin nhân viên 
    # nếu không hợp lệ hiển thị cảnh báo
# dùng vòng lặp for chạy 3 lần

for employee_index in range(1, 4):

    print(f"--- Nhân viên {employee_index} ---")

    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id.strip() == "" or employee_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")
    else:
        print(f"Mã nhân viên : {employee_id}")
        print(f"Họ và tên    : {employee_name}")
        print(f"Phòng ban    : {department}")

print("Đã hoàn tất onboarding cho 3 nhân sự.")
print("Chương trình kết thúc.")