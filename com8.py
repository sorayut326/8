import tkinter as tk

def calc_area():
    try:
        base = float(entry_base.get())
        height = float(entry_height.get())
        area = 0.5 * base * height
        label_result.config(text=f"พื้นที่สามเหลี่ยม = {area:.2f}")
    except ValueError:
        label_result.config(text="กรุณากรอกตัวเลขให้ถูกต้อง!")

# สร้างหน้าต่างหลัก
root = tk.Tk()
root.title("โปรแกรมคำนวณพื้นที่สามเหลี่ยม")
root.geometry("300x250")

# ช่องกรอกฐาน
tk.Label(root, text="กรอกค่าฐาน:").pack()
entry_base = tk.Entry(root, font=("Arial", 12))
entry_base.pack(pady=5)

# ช่องกรอกสูง
tk.Label(root, text="กรอกค่าสูง:").pack()
entry_height = tk.Entry(root, font=("Arial", 12))
entry_height.pack(pady=5)

# ปุ่มคำนวณ
btn_calc = tk.Button(root, text="คำนวณพื้นที่", command=calc_area, font=("Arial", 14))
btn_calc.pack(pady=15)

# ป้ายแสดงผล
label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=10)

root.mainloop()
