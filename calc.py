import tkinter as tk
from math import sin, cos, tan, radians
def press(v):
    entry.insert(tk.END, v)
def clear():
    entry.delete(0, tk.END)
def cal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "ERROR")
def sci_func(func):
    try:
        value = float(entry.get())
        result = func(radians(value))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "ERROR")
root = tk.Tk()
root.title("Scientific Calculator")
root.configure(bg="#1e1e1e")
root.resizable(False, False)
entry = tk.Entry(root, font=("Arial", 20),
                 bg="#2d2d2d", fg="white",
                 bd=1, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)
buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]
row = 1
col = 0
for b in buttons:
    if b == '=':
        cmd = cal
    else:
        cmd = lambda x=b: press(x)
    tk.Button(root, text=b, command=cmd,
              font=("Segoe UI", 14),
              width=5, height=2,
              bg="#ff9500" if b in "+-*/=" else "#3a3a3a",
              fg="white", bd=0).grid(row=row, column=col, padx=6, pady=6)
    col += 1
    if col == 4:
        col = 0
        row += 1
tk.Button(root, text="sin", command=lambda: sci_func(sin),
          font=("Segoe UI", 14), width=5, height=2,
          bg="#3a3a3a", fg="white", bd=0).grid(row=row, column=0, padx=6, pady=6)
tk.Button(root, text="cos", command=lambda: sci_func(cos),
          font=("Segoe UI", 14), width=5, height=2,
          bg="#3a3a3a", fg="white", bd=0).grid(row=row, column=1, padx=6, pady=6)
tk.Button(root, text="tan", command=lambda: sci_func(tan),
          font=("Segoe UI", 14), width=5, height=2,
          bg="#3a3a3a", fg="white", bd=0).grid(row=row, column=2, padx=6, pady=6)
tk.Button(root, text="C", command=clear,
          font=("Segoe UI", 21),
          width=17, height=2,
          bg="#ff9500", fg="white", bd=0).grid(row=row, column=3, padx=6, pady=6)
root.mainloop()
