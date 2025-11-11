# main.py
# Front-end GUI connecting to backend modules

import tkinter as tk
from backend.file_module import save_to_csv, load_from_csv
from tkinter import ttk, messagebox
from backend.tree_module import BST
from backend.analysis_module import analyze

tree = BST()
existing_records = load_from_csv()
for r in existing_records:
    tree.insert(r[0], r[1], r[2])


def add_student():
    roll = roll_var.get().strip()
    name = name_var.get().strip()
    try:
        marks = int(marks_var.get().strip())
    except ValueError:
        messagebox.showerror("Error", "Marks must be an integer.")
        return

    if roll == "" or name == "":
        messagebox.showerror("Error", "Please fill all fields.")
        return

    tree.insert(roll, name, marks)
    messagebox.showinfo("Success", f"Added {name} successfully!")
    roll_var.set("")
    name_var.set("")
    marks_var.set("")
    display_students()

def display_students():
    records = tree.inorder(tree.root)
    for row in student_table.get_children():
        student_table.delete(row)
    for r in records:
        student_table.insert("", tk.END, values=r)

def analyze_results():
    records = tree.inorder(tree.root)
    result = analyze(records)
    if not result:
        messagebox.showwarning("Warning", "No student records found!")
        return

    msg = (
        f"Average Marks: {result['average']}\n\n"
        f"Topper: {result['topper'][1]} ({result['topper'][2]} marks)\n"
        f"Lowest: {result['lowest'][1]} ({result['lowest'][2]} marks)\n\n"
        f"Sorted Marks: {result['sorted_marks']}"
    )
    messagebox.showinfo("Result Analysis", msg)

# GUI setup
root = tk.Tk()
root.title("Student Result Analysis - Trees & Sorting")
root.geometry("720x520")
root.configure(bg="#f7f7f7")

title = tk.Label(root, text="🎓 Student Result Analysis",
                 font=("Helvetica", 18, "bold"), bg="#f7f7f7", fg="#2c3e50")
title.pack(pady=15)

form_frame = tk.Frame(root, bg="#f7f7f7")
form_frame.pack()

tk.Label(form_frame, text="Roll No:", bg="#f7f7f7").grid(row=0, column=0, padx=8, pady=5, sticky="e")
tk.Label(form_frame, text="Name:", bg="#f7f7f7").grid(row=1, column=0, padx=8, pady=5, sticky="e")
tk.Label(form_frame, text="Marks:", bg="#f7f7f7").grid(row=2, column=0, padx=8, pady=5, sticky="e")

roll_var = tk.StringVar()
name_var = tk.StringVar()
marks_var = tk.StringVar()

tk.Entry(form_frame, textvariable=roll_var, width=25).grid(row=0, column=1, pady=5)
tk.Entry(form_frame, textvariable=name_var, width=25).grid(row=1, column=1, pady=5)
tk.Entry(form_frame, textvariable=marks_var, width=25).grid(row=2, column=1, pady=5)

button_frame = tk.Frame(root, bg="#f7f7f7")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Add Student", command=add_student, bg="#27ae60", fg="white", width=15).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Show All", command=display_students, bg="#2980b9", fg="white", width=15).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="Analyze Results", command=analyze_results, bg="#8e44ad", fg="white", width=15).grid(row=0, column=2, padx=10)

# Table
columns = ("Roll No", "Name", "Marks")
student_table = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    student_table.heading(col, text=col)
    student_table.column(col, anchor="center", width=200)
student_table.pack(pady=10)

def on_close():
    records = tree.inorder(tree.root)
    save_to_csv(records)
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()

root.mainloop()
