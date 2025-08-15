import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("คำนวณพื้นที่สามเหลี่ยม")
root.geometry("300x200")

def calc_area():
    try:
        base = float(base_var.get())
        height = float(height_var.get())
        area = 0.5 * base * height
        messagebox.showinfo("ผลลัพธ์", f"พื้นที่สามเหลี่ยม = {area}")
    except ValueError:
        messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกตัวเลขเท่านั้น")

base_var = tk.StringVar()
height_var = tk.StringVar()

ttk.Label(root, text="ความยาวฐาน:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
ttk.Entry(root, textvariable=base_var).grid(row=0, column=1, padx=10, pady=10)

ttk.Label(root, text="ความสูง:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
ttk.Entry(root, textvariable=height_var).grid(row=1, column=1, padx=10, pady=10)

ttk.Button(root, text="คำนวณ", command=calc_area).grid(row=2, column=0, columnspan=2, pady=15)

root.mainloop()
