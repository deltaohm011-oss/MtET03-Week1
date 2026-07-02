import tkinter as tk

def button_click(item):
    """ฟังก์ชันสำหรับรับค่าเมื่อกดปุ่มตัวเลขหรือเครื่องหมาย"""
    current = display_var.get()
    display_var.set(current + str(item))

def button_clear():
    """ฟังก์ชันสำหรับล้างหน้าจอ (ปุ่ม C)"""
    display_var.set("")

def button_equal():
    """ฟังก์ชันสำหรับคำนวณผลลัพธ์ (ปุ่ม =)"""
    try:
        # ใช้ eval เพื่อคำนวณสมการทางคณิตศาสตร์จากข้อความ
        result = str(eval(display_var.get()))
        display_var.set(result)
    except ZeroDivisionError:
        display_var.set("Error: Div by 0")
    except Exception:
        display_var.set("Error")

# สร้างหน้าต่างหลัก
root = tk.Tk()
root.title("Red Calculator")
root.geometry("400x450")
root.configure(bg="#8B0000") # พื้นหลังเครื่องคิดเลขสีแดงเข้ม
root.resizable(0, 0) # ล็อกขนาดหน้าต่างไม่ให้ขยายได้

# ตัวแปรสำหรับเก็บข้อความบนหน้าจอ
display_var = tk.StringVar()

# หน้าจอแสดงผล (Display)
display = tk.Entry(
    root, 
    textvariable=display_var, 
    font=('Helvetica', 24, 'bold'), 
    bg="#FFEBEE", # สีพื้นหลังจอ (ชมพูอ่อน)
    fg="#B71C1C", # สีตัวอักษรบนจอ
    bd=0, 
    justify="right"
)
display.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20, pady=15, padx=10)

# การตั้งค่าสไตล์ของปุ่ม
btn_font = ('Helvetica', 16, 'bold')
btn_fg = "white"
btn_active_bg = "#FF5252" # สีตอนกดปุ่ม
btn_active_fg = "white"

def create_button(text, row, col, command, bg="#E53935"):
    """ฟังก์ชันผู้ช่วยสำหรับสร้างปุ่มเพื่อลดความซ้ำซ้อนของโค้ด"""
    btn = tk.Button(
        root, text=text, font=btn_font, bg=bg, fg=btn_fg,
        activebackground=btn_active_bg, activeforeground=btn_active_fg,
        command=command, height=2, width=5, bd=0, cursor="hand2"
    )
    btn.grid(row=row, column=col, padx=5, pady=5)
    return btn

# แถวที่ 1
create_button('7', 1, 0, lambda: button_click(7))
create_button('8', 1, 1, lambda: button_click(8))
create_button('9', 1, 2, lambda: button_click(9))
create_button('÷', 1, 3, lambda: button_click('/'), bg="#D32F2F") # ปุ่มเครื่องหมายสีเข้มขึ้นนิดนึง

# แถวที่ 2
create_button('4', 2, 0, lambda: button_click(4))
create_button('5', 2, 1, lambda: button_click(5))
create_button('6', 2, 2, lambda: button_click(6))
create_button('×', 2, 3, lambda: button_click('*'), bg="#D32F2F")

# แถวที่ 3
create_button('1', 3, 0, lambda: button_click(1))
create_button('2', 3, 1, lambda: button_click(2))
create_button('3', 3, 2, lambda: button_click(3))
create_button('-', 3, 3, lambda: button_click('-'), bg="#D32F2F")

# แถวที่ 4
create_button('C', 4, 0, button_clear, bg="#B71C1C") # ปุ่ม Clear สีแดงเข้มพิเศษ
create_button('0', 4, 1, lambda: button_click(0))
create_button('=', 4, 2, button_equal, bg="#B71C1C") # ปุ่ม = สีแดงเข้มพิเศษ
create_button('+', 4, 3, lambda: button_click('+'), bg="#D32F2F")

# เริ่มต้นการทำงานของโปรแกรม
root.mainloop()