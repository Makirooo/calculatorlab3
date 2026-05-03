import tkinter as tk
from tkinter import messagebox
import math

just_calculated = False   # флаг, что только что был выведен результат

def evaluate_expression(expression):
    try:
        result = eval(expression)
        return result
    except ZeroDivisionError:
        messagebox.showerror("Ошибка", "Деление на ноль!")
        return None
    except Exception as e:
        messagebox.showerror("Ошибка", f"Некорректное выражение: {e}")
        return None

def calculate():
    global just_calculated
    expression = entry.get()
    result = evaluate_expression(expression)
    if result is not None:
        entry.delete(0, tk.END)
        entry.insert(0, f"{result:.2f}")
        just_calculated = True

def calculate_fn1():
    global just_calculated
    try:
        x = float(entry.get())
        if x > -6:
            result = (math.sqrt(x + 5)) / 2
            entry.delete(0, tk.END)
            entry.insert(0, f"{result:.2f}")
            just_calculated = True
        else:
            messagebox.showerror("Ошибка", "Значение x должно быть больше -6.")
    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректное число!")
    except Exception as e:
        messagebox.showerror("Ошибка", str(e))

def insert_symbol(symbol):
    global just_calculated
    if just_calculated and symbol not in ('=', 'Fn1'):
        entry.delete(0, tk.END)
        just_calculated = False
    entry.insert(tk.END, symbol)

def clear_entry():
    global just_calculated
    entry.delete(0, tk.END)
    just_calculated = False

root = tk.Tk()
root.title("Калькулятор")
entry = tk.Entry(root, width=30)
entry.grid(row=0, column=0, columnspan=4, sticky="nsew")

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(root, text=text, command=calculate)
    else:
        btn = tk.Button(root, text=text, command=lambda t=text: insert_symbol(t))
    btn.grid(row=row, column=col, sticky='nsew')

btn_fn1 = tk.Button(root, text='Fn1', command=calculate_fn1)
btn_fn1.grid(row=5, column=0, sticky='nsew')

# КНОПКА ОЧИСТКИ (C) — исправление баг-репорта №2
btn_clear = tk.Button(root, text='C', command=clear_entry)
btn_clear.grid(row=5, column=1, sticky='nsew')

for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()

root.mainloop()
i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()

root.mainloop()
i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()

