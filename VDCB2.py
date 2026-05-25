# Phân tích lỗi:
# Dò luồng thực thi của chương trình: Chương trình sẽ yêu cầ nhập vào tên bệnh nhân và cân nặng, Sau đó in ra các thông tin đó và cuối cùng sẽ có một dòng để kiểm tra xem kiểu dữ liệu đang lưu cân nặng
# Giải thích đặc điểm của input() trong Python: input() sẽ dừng chương trình đang chạy để chờ dữ liệu đầu vào từ bàn phím của người dùng.
# Nguyên nhân nhập số nhưng dữ liệu được lưu dưới dạng chuỗi là vì: Input() mặc định sẽ nhận vào kiểu chuỗi vì thế khi không ép kiểu thì nhập vào số python cũng hiểu đó là một chuỗi ký tự

# Sửa lỗi
# Viết lại mã nguồn đúng chuẩn, áp dụng ép kiểu type casting
# Đảm bảo sau khi sửa, lệnh kiểm tra print(type(cân_nặng)) phải trả về <class 'float'>
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : " , name_patient)
print("Cân nặng đã nhập : " , weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : " , type(weight))
