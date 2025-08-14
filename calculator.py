import tkinter as tk
from tkinter import messagebox


def press(num):
    global expression
    expression += str(num)
    equation.set(expression)


def equalpress():
    try:
        global expression
        result = str(eval(expression))  
        equation.set(result)
        expression = result
    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero is not allowed!")
        expression = ""
        equation.set("")
    except:
        messagebox.showerror("Error", "Invalid Input!")
        expression = ""
        equation.set("")


def clear():
    global expression
    expression = ""
    equation.set("")


root = tk.Tk()
root.title("Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#222222")

expression = ""
equation = tk.StringVar()


entry_field = tk.Entry(root, textvariable=equation, font=("Arial", 24), bd=10, insertwidth=2, width=15,
                       borderwidth=4, relief="ridge", bg="#000", fg="white", justify="right")
entry_field.grid(row=0, column=0, columnspan=4, pady=20, padx=10)


def create_button(text, row, col, bg="#333333", fg="white"):
    return tk.Button(root, text=text, fg=fg, bg=bg, font=("Arial", 18), height=2, width=5,
                     command=lambda: press(text)).grid(row=row, column=col, padx=5, pady=5)


buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3, "#FF9500"),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3, "#FF9500"),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3, "#FF9500"),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2, "#FF9500")
]

for btn in buttons:
    if len(btn) == 3:
        create_button(btn[0], btn[1], btn[2])
    else:
        create_button(btn[0], btn[1], btn[2], bg=btn[3])


tk.Button(root, text="C", fg="white", bg="#FF3B30", font=("Arial", 18), height=2, width=5,
          command=clear).grid(row=4, column=3, padx=5, pady=5)

tk.Button(root, text="=", fg="white", bg="#34C759", font=("Arial", 18), height=2, width=22,
          command=equalpress).grid(row=5, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()
