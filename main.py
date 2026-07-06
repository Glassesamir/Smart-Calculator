import customtkinter as ctk
from tkinter import messagebox
import math

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()

root.title("🧮 ماشین حساب حرفه‌ای")
root.geometry("420x620")
root.resizable(False, False)
root.configure(fg_color="#1E1E2E")
expr=""
history=[]

display = ctk.CTkEntry(
    root,
    width=390,
    height=60,
    font=("Tahoma",26,"bold"),
    justify="right",
    corner_radius=15
)

display.pack(pady=20)

def add(v):
    global expr
    expr+=v
    display.delete(0,"end")
    display.insert(0,expr)
def clear():
    global expr
    expr=""
    display.delete(0,"end")
    display.insert(0,expr)
def equal():
    global expr
    try:
        res=str(eval(expr))
        history.append(expr+" = "+res)
        expr = res
        display.delete(0, "end")
        display.insert(0, expr)
    except ZeroDivisionError:
        messagebox.showerror("خطا","تقسیم بر صفر مجاز نیست.")
    except Exception:
        messagebox.showerror("خطا","عبارت نامعتبر است.")
def sqrt():
    global expr
    try:
        v = float(display.get())
        if v < 0:
            raise ValueError

        r = str(math.sqrt(v))
        history.append(f"√{v} = {r}")

        display.delete(0, "end")
        display.insert(0, r)

        expr = r

    except:
        messagebox.showerror("خطا", "عدد معتبر وارد کنید.")
def show_history():
    messagebox.showinfo("تاریخچه","\n".join(history) if history else "تاریخچه خالی است.")

btns=[
['7','8','9','/'],
['4','5','6','*'],
['1','2','3','-'],
['0','.','%','+']
]
for row in btns:
    f = ctk.CTkFrame(root, fg_color="transparent")
    f.pack()

    for b in row:
        ctk.CTkButton(
            f,
            text=b,
            width=75,
            height=55,
            corner_radius=12,
            font=("Tahoma",16,"bold"),
            command=lambda x=b: add(x)
        ).pack(side="left", padx=2, pady=2)

f = ctk.CTkFrame(root, fg_color="transparent")
f.pack()

for t, c in [("C", clear), ("√", sqrt), ("=", equal), ("تاریخچه", show_history)]:
    ctk.CTkButton(
        f,
        text=t,
        width=75,
        height=55,
        corner_radius=12,
        font=("Tahoma",16,"bold"),
        command=c
    ).pack(side="left", padx=2, pady=2)
root.mainloop()
