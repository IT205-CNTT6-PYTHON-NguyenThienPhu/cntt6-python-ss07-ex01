# (1) phân tích lỗi:
# - vì sao các lệnh như strip(), title(), upper(), lower() không làm thay đổi biến ban đầu?
# - trả lời: vì trong python, chuỗi (string) là kiểu dữ liệu bất biến (immutable). các phương thức này không tác động lên chuỗi gốc mà sẽ sinh ra một chuỗi mới.
# - ở code cũ, lập trình viên chỉ gọi lệnh mà không gán lại giá trị, khiến kết quả mới bị vứt bỏ, còn biến cũ vẫn giữ nguyên chuỗi rác ban đầu.
# - muốn có hiệu lực, ta bắt buộc phải gán kết quả trả về đè lên lại biến cũ (ví dụ: a = a.strip()) hoặc gán sang một biến mới.

# (2) sửa lỗi:
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)