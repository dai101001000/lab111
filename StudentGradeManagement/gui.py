
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "students.json"


# Đọc dữ liệu
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Lưu dữ liệu
def save_students():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


# Tính xếp loại
def classify_student(average):
    if average >= 8:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5:
        return "Trung bình"
    return "Yếu"


# Hiển thị danh sách
def display_students(data=None):
    for item in table.get_children():
        table.delete(item)

    if data is None:
        data = students

    for student in data:
        table.insert("", "end", values=(
            student["id"],
            student["name"],
            student["math"],
            student["python"],
            student["english"],
            student["average"],
            student["classification"]
        ))


# Thêm sinh viên
def add_student():
    student_id = entry_id.get().strip()
    name = entry_name.get().strip()

    if not student_id or not name:
        messagebox.showwarning(
            "Thông báo", "Vui lòng nhập mã và họ tên!"
        )
        return

    for student in students:
        if student["id"] == student_id:
            messagebox.showwarning(
                "Thông báo", "Mã sinh viên đã tồn tại!"
            )
            return

    try:
        math = float(entry_math.get())
        python = float(entry_python.get())
        english = float(entry_english.get())

        if any(score < 0 or score > 10
               for score in [math, python, english]):
            messagebox.showerror(
                "Lỗi", "Điểm phải từ 0 đến 10!"
            )
            return

    except ValueError:
        messagebox.showerror(
            "Lỗi", "Điểm phải là số hợp lệ!"
        )
        return

    average = round((math + python + english) / 3, 2)

    student = {
        "id": student_id,
        "name": name,
        "math": math,
        "python": python,
        "english": english,
        "average": average,
        "classification": classify_student(average)
    }

    students.append(student)
    save_students()
    display_students()
    clear_inputs()

    messagebox.showinfo(
        "Thành công", "Đã thêm sinh viên!"
    )


# Xóa sinh viên
def delete_student():
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Thông báo", "Hãy chọn sinh viên cần xóa!"
        )
        return

    confirm = messagebox.askyesno(
        "Xác nhận", "Bạn có chắc muốn xóa sinh viên này?"
    )

    if confirm:
        student_id = table.item(selected[0])["values"][0]

        for student in students:
            if student["id"] == student_id:
                students.remove(student)
                break

        save_students()
        display_students()


# Tìm kiếm sinh viên
def search_student():
    keyword = entry_search.get().strip().lower()

    result = [
        student for student in students
        if keyword in student["id"].lower()
        or keyword in student["name"].lower()
    ]

    display_students(result)


# Xóa nội dung ô nhập
def clear_inputs():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_math.delete(0, tk.END)
    entry_python.delete(0, tk.END)
    entry_english.delete(0, tk.END)


# Làm mới danh sách
def refresh_students():
    entry_search.delete(0, tk.END)
    display_students()


# ==============================
# TẠO GIAO DIỆN
# ==============================

students = load_students()

root = tk.Tk()
root.title("Student Grade Management")
root.geometry("1050x650")
root.configure(bg="#F0F4F8")

# Tiêu đề
title = tk.Label(
    root,
    text="QUẢN LÝ ĐIỂM SINH VIÊN",
    font=("Arial", 22, "bold"),
    bg="#F0F4F8",
    fg="#1E3A5F"
)
title.pack(pady=20)

# Khung nhập thông tin
form = tk.LabelFrame(
    root,
    text="Thông tin sinh viên",
    font=("Arial", 12, "bold"),
    bg="white",
    padx=15,
    pady=15
)
form.pack(fill="x", padx=25, pady=10)

# Các ô nhập liệu
fields = [
    ("Mã sinh viên", 0, 0),
    ("Họ tên", 0, 2),
    ("Điểm Toán", 1, 0),
    ("Điểm Python", 1, 2),
    ("Điểm Tiếng Anh", 2, 0)
]

for text, row, col in fields:
    tk.Label(
        form,
        text=text,
        font=("Arial", 10),
        bg="white"
    ).grid(row=row, column=col, padx=10, pady=8, sticky="w")

entry_id = tk.Entry(form, width=25, font=("Arial", 10))
entry_id.grid(row=0, column=1, padx=10, pady=8)

entry_name = tk.Entry(form, width=25, font=("Arial", 10))
entry_name.grid(row=0, column=3, padx=10, pady=8)

entry_math = tk.Entry(form, width=25, font=("Arial", 10))
entry_math.grid(row=1, column=1, padx=10, pady=8)

entry_python = tk.Entry(form, width=25, font=("Arial", 10))
entry_python.grid(row=1, column=3, padx=10, pady=8)

entry_english = tk.Entry(form, width=25, font=("Arial", 10))
entry_english.grid(row=2, column=1, padx=10, pady=8)

# Các nút chức năng
buttons = tk.Frame(root, bg="#F0F4F8")
buttons.pack(pady=10)

tk.Button(
    buttons, text="Thêm sinh viên",
    command=add_student,
    bg="#2563EB", fg="white",
    font=("Arial", 10, "bold"),
    width=16
).grid(row=0, column=0, padx=8)

tk.Button(
    buttons, text="Xóa sinh viên",
    command=delete_student,
    bg="#DC2626", fg="white",
    font=("Arial", 10, "bold"),
    width=16
).grid(row=0, column=1, padx=8)

tk.Button(
    buttons, text="Làm mới",
    command=clear_inputs,
    bg="#64748B", fg="white",
    font=("Arial", 10, "bold"),
    width=16
).grid(row=0, column=2, padx=8)

# Tìm kiếm
search_frame = tk.Frame(root, bg="#F0F4F8")
search_frame.pack(pady=10)

tk.Label(
    search_frame,
    text="Tìm kiếm:",
    font=("Arial", 11),
    bg="#F0F4F8"
).pack(side="left", padx=5)

entry_search = tk.Entry(search_frame, width=30, font=("Arial", 10))
entry_search.pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Tìm",
    command=search_student,
    bg="#0D9488", fg="white",
    width=10
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Hiển thị tất cả",
    command=refresh_students,
    width=15
).pack(side="left", padx=5)

# Bảng danh sách
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=25, pady=15)

columns = (
    "id", "name", "math", "python",
    "english", "average", "classification"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

headers = {
    "id": "Mã SV",
    "name": "Họ tên",
    "math": "Toán",
    "python": "Python",
    "english": "Tiếng Anh",
    "average": "Điểm TB",
    "classification": "Xếp loại"
}

for col in columns:
    table.heading(col, text=headers[col])
    table.column(col, width=120, anchor="center")

table.pack(fill="both", expand=True)

# Hiển thị dữ liệu ban đầu
display_students()

# Chạy giao diện
root.mainloop()
