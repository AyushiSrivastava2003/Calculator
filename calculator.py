import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Modern Calculator")
root.geometry("350x500")
root.eval('tk::PlaceWindow . center')   # center the window
root.config(bg="#222831")

entry = tk.Entry(root, font=("Poppins", 24, "bold"),
                 borderwidth=0, relief="flat", justify="right",
                 bg="#393E46", fg="white")
entry.pack(pady=30, padx=20, fill="x")

def button_click(value):
    entry.insert(tk.END, value)

def button_clear():
    entry.delete(0, tk.END)

def button_equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except Exception:
        messagebox.showerror("Error", "Invalid Input")

frame = tk.Frame(root, bg="#222831")
frame.pack()

# NOTE: 'bg' removed from btn_style to avoid duplicate-kwarg error.
btn_style = {
    "font": ("Poppins", 18, "bold"),
    "width": 5,
    "height": 2,
    "borderwidth": 0,
    "relief": "ridge",
    "fg": "white",
    "activebackground": "#007B83",
    "activeforeground": "white"
}

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3)
]

for (text, row, col) in buttons:
    color = "#FF5722" if text == "C" else "#00ADB5"
    # set command properly (avoid calling functions at creation time)
    if text == 'C':
        cmd = button_clear
    else:
        cmd = lambda val=text: button_click(val)
    btn = tk.Button(frame, text=text, bg=color, command=cmd, **btn_style)
    btn.grid(row=row, column=col, padx=5, pady=5)

equal_btn = tk.Button(root, text="=", font=("Poppins", 20, "bold"),
                      width=22, height=2, bg="#FFD369", fg="#222831",
                      activebackground="#E0B847", activeforeground="#222831",
                      borderwidth=0, relief="ridge", command=button_equal)
equal_btn.pack(pady=10)

footer = tk.Label(root, text="✨ Designed by Ayushi Srivastava", font=("Poppins", 10), bg="#355B69", fg="white")
footer.pack(side="bottom", pady=10)

# Optional: keyboard support
def key_press(event):
    ch = event.char
    if ch.isdigit() or ch in "+-*/.":
        button_click(ch)
    elif event.keysym == "Return":
        button_equal()
    elif event.keysym == "BackSpace":
        cur = entry.get()
        if cur:
            entry.delete(len(cur)-1)   # delete last character
    elif ch.lower() == 'c':
        button_clear()

root.bind("<Key>", key_press)

root.mainloop()
