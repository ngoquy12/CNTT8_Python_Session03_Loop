# Vòng lặp for
# for index in list/string/range()/tuple/dict:
#     # block code

# range(): Tạo ra một dãy số nguyên. Lưu ý: range(1, 5) => 1, 2, 3, 4
# In ra dãy số từ 1 đến 10
for value in range(1, 11):
    print(value)

# Dùng range() chỉ cho tham số là stop: Nếu không sử dụng start, thì mặc định là 0
for value in range(11):
    print(value)

# In ra các số chẵn từ 0 đến 10
for value in range(0, 11, 2):
    print(value)

# Tính tổng các số từ 1 đến 10

total = 0

# Tạo 1 dãy số từ 1 đến 10
for value in range(1, 11):
    # Cộng dồn các giá trị trong dãy số
    total += value

print(f"total = {total}")


print("----- Vòng lặp while ------ ")
# while condition:
#     # block code
#     # Tăng giá trị của biến khởi tạo làm điều kiện

# In ra các số từ 1 đến 10 bằng while
initial_value = 1

while initial_value <= 10:
    print(initial_value)

    # Tăng giá trị của initial_value lên 1 đơn vị
    initial_value += 1

# Xây dựng ứng dụng đăng nhập, cho phép người dùng nhập mật khẩu tối đa 3 lần
# Nếu nhập đúng sẽ in thông báo thành công, nếu nhập quá 3 lần sẽ in thông báo
# khóa tài khoản

# Mật khẩu đúng
password = "123456"

# Biến phát hiện khi nào đăng nhập thành công
isSuccess = False

# Biến đếm số lần đăng nhập thất bại
counter_login_failed = 0

# Điều kiện dừng
# while not isSuccess and counter_login_failed < 3:  # Điều kiện chạy
#     password_input = input("Vui lòng nhập mật khẩu: ")

#     # Logic xử lý
#     if password_input == password:
#         print('Đăng nhập thành công')

#         isSuccess = True
#     else:
#         print("Đăng nhập thất bại")

#         # Tăng biến đếm số lần thất bại lên 1
#         counter_login_failed += 1

# Tạo ứng dụng in ra bảng cửu chương từ 2 đến 9 (Dùng for)
for first_value in range(2, 10):
    print(f"Bảng cửu chương {first_value}")
    # Tạo ra dãy số từ 1 đến 10
    for second_value in range(1, 11):
        print(f"{first_value} x {second_value} = {first_value * second_value}")
