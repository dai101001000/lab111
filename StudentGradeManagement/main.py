
import json
import os

FILE_NAME = "students.json"


# 1. Đọc dữ liệu sinh viên
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


# 2. Lưu dữ liệu sinh viên
def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


# 3. Nhập điểm hợp lệ
def input_score(subject):
    while True:
        try:
            score = float(input(f"Nhập điểm {subject}: "))

            if 0 <= score <= 10:
                return score

            print("Điểm phải nằm trong khoảng 0 đến 10!")

        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")


# 4. Xếp loại học lực
def classify_student(average):
    if average >= 8:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5:
        return "Trung bình"
    else:
        return "Yếu"


# 5. Thêm sinh viên
def add_student(students):
    student_id = input("Nhập mã sinh viên: ").strip()

    if not student_id:
        print("Mã sinh viên không được để trống!")
        return

    for student in students:
        if student["id"] == student_id:
            print("Mã sinh viên đã tồn tại!")
            return

    name = input("Nhập họ tên: ").strip()

    if not name:
        print("Họ tên không được để trống!")
        return

    math = input_score("Toán")
    python = input_score("Python")
    english = input_score("Tiếng Anh")

    average = (math + python + english) / 3

    student = {
        "id": student_id,
        "name": name,
        "math": math,
        "python": python,
        "english": english,
        "average": round(average, 2),
        "classification": classify_student(average)
    }

    students.append(student)
    save_students(students)

    print("Thêm sinh viên thành công!")


# 6. Hiển thị danh sách sinh viên
def display_students(students):
    if not students:
        print("Danh sách sinh viên đang trống!")
        return

    print("\n========== DANH SÁCH SINH VIÊN ==========")

    for student in students:
        print("----------------------------------------")
        print("Mã SV:", student["id"])
        print("Họ tên:", student["name"])
        print("Điểm Toán:", student["math"])
        print("Điểm Python:", student["python"])
        print("Điểm Tiếng Anh:", student["english"])
        print("Điểm trung bình:", student["average"])
        print("Xếp loại:", student["classification"])


# 7. Tìm kiếm sinh viên
def search_student(students):
    student_id = input("Nhập mã sinh viên cần tìm: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nĐã tìm thấy sinh viên:")
            print("Mã SV:", student["id"])
            print("Họ tên:", student["name"])
            print("Điểm trung bình:", student["average"])
            print("Xếp loại:", student["classification"])
            return

    print("Không tìm thấy sinh viên!")


# 8. Xóa sinh viên
def delete_student(students):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip()

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("Xóa sinh viên thành công!")
            return

    print("Không tìm thấy sinh viên!")


# 9. Chương trình chính
def main():
    students = load_students()

    while True:
        print("\n========== QUẢN LÝ ĐIỂM SINH VIÊN ==========")
        print("1. Thêm sinh viên")
        print("2. Hiển thị danh sách sinh viên")
        print("3. Tìm kiếm sinh viên")
        print("4. Xóa sinh viên")
        print("5. Thoát chương trình")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            print("Đã thoát chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
