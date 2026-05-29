# Lựa chọn từ người dùng (y/n)
choice = True

while choice:
    # Nhập số lượng nhân viên
    employee_quantity = int(input("Mời bạn nhập số lượng nhân viên: "))

    # Nhập thông tin cho từng nhân viên (for)
    for employee_id in range(0, employee_quantity):
        print(f"Nhập thông tin cho nhân viên số {employee_id + 1}: ")
        full_name = input("Nhập họ và tên: ")
        work_date = int(input("Nhập số ngày đi làm: "))

        print("--- Thông tin nhân viên ---")
        print(f"Họ và tên: {full_name}")
        print(f"Số ngày đi làm: {work_date}")

        # Kiểm tra để đánh giá nhân viên
        if work_date > 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")

        confirm = input("Bạn có muốn tiếp tục chương trình? (y/n): ")

        if (confirm == "y"):
            choice = False
