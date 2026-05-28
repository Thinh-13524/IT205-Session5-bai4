# Phân tích và thiết kế giải pháp
# Input
# branch_count: số lượng chi nhánh
# student_count: số học viên đi học mỗi lớp
# Mỗi chi nhánh có 2 lớp
# Output
# Nếu student_count < 0:
# Số học viên không hợp lệ. Vui lòng nhập lại.
# Nếu student_count == 0:
# Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.
# Nếu student_count >= 20:
# Lớp học ổn định
# Nếu student_count < 20:
# Lớp cần được nhắc nhở theo dõi
# Giải pháp
# Nhập số lượng chi nhánh
# Dùng vòng lặp for duyệt từng chi nhánh
# Mỗi chi nhánh lặp 2 lớp
# Dùng while kiểm tra nhập hợp lệ:
# < 0 -> nhập lại
# = 0 -> bỏ qua đánh giá
# >= 20 -> lớp ổn định
# < 20 -> cần nhắc nhở
# Pseudocode
# Nhập branch_count
# For mỗi chi nhánh:
# For 2 lớp:
# While True:
# nhập student_count
# Nếu student_count < 0:
# báo lỗi
# nhập lại
# Nếu student_count == 0:
# thông báo vắng toàn bộ
# break
# Nếu student_count >= 20:
# in lớp học ổn định
# break
# Ngược lại:
# in lớp cần nhắc nhở
# break

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = 2
for branch in range(1,branch_count+1):
    print(f"\nChi nhánh {branch}:")
    for classroom in range(1,class_count+1):
        while True:
            student_count = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))
            if student_count <0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại")
                continue
            if student_count== 20:
                print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                break
            if student_count >=20:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")
            else: 
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")
            break