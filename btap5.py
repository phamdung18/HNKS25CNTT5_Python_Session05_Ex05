'''input
Lựa chọn menu 
Số lượng chi nhánh 
Số lớp học của từng chi nhánh 
Số học viên của từng lớp 
output
Chức năng 1
Hiển thị:
Tổng số học viên từng chi nhánh
Chi nhánh có nhiều học viên nhất
Danh sách lớp dưới 10 học viên
Hoặc thông báo không có lớp nào dưới 10 học viên
Chức năng 2 hiển thị hướng dẫn sử dụng chương trình.
Chức năng 3 hiển thị thoát chương trình'''
'''giải pháp
Dùng while True để hiển thị menu liên tục
Dùng if elif else để xử lý chức năng
Dùng vòng lặp lồng nhau:
Vòng ngoài duyệt chi nhánh
Vòng trong duyệt lớp học
Dùng biến tổng để tính tổng học viên từng chi nhánh
Dùng biến lưu chi nhánh lớn nhất
Dùng danh sách để lưu các lớp dưới 10 học viên'''

while True:
    print("\nMENU")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    choice = int(input("Nhập lựa chọn: "))
    if choice == 1:
        branch_number = int(input("Nhập số lượng chi nhánh: "))
        max_students = 0
        max_branch = 0
        low_class_list = []
        for i in range(branch_number):
            print(f"\nChi nhánh {i + 1}")
            class_number = int(input("Nhập số lượng lớp học: "))
            total_students = 0
            for j in range(class_number):
                while True:
                    student_number = int(
                        input(f"Nhập số học viên lớp {j + 1}: ")
                    )
                    if student_number < 0:
                        print("Số học viên không hợp lệ. Nhập lại!")
                    else:
                        break
                total_students += student_number
                if student_number < 10:
                    low_class_list.append(
                        f"Chi nhánh {i + 1} - Lớp {j + 1}"
                    )
            print(
                f"Tổng số học viên chi nhánh {i + 1}: "
                f"{total_students}"
            )
            if total_students > max_students:

                max_students = total_students
                max_branch = i + 1
        print(
            f"\nChi nhánh có nhiều học viên nhất: "
            f"Chi nhánh {max_branch} "
            f"({max_students} học viên)"
        )
        if len(low_class_list) == 0:
            print("Không có lớp nào dưới 10 học viên")
        else:
            print("\nDanh sách lớp dưới 10 học viên:")
            for low_class in low_class_list:
                print(low_class)
    elif choice == 2:
        print("\nHƯỚNG DẪN")
        print("1. Nhập số lượng chi nhánh")
        print("2. Nhập số lớp học từng chi nhánh")
        print("3. Nhập số học viên từng lớp")
        print("4. Hệ thống sẽ tự động thống kê")
    elif choice == 3:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")