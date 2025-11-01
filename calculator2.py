import tkinter as tk

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen.delete(0, tk.END)
            screen.insert(0, result)
        except Exception:
            screen.delete(0, tk.END)
            screen.insert(0, "Error")
    elif text == "C":
        screen.delete(0, tk.END)
    else:
        screen.insert(tk.END, text)

# window setup
root = tk.Tk()
root.title("My Calculator 🧮")
root.geometry("300x400")

# display screen
screen = tk.Entry(root, font="lucida 20 bold", justify="right")
screen.pack(fill=tk.X, ipadx=8, padx=10, pady=10)

# button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn_text in row:
        button = tk.Button(frame, text=btn_text, font="lucida 15 bold", height=2, width=5)
        button.pack(side="left", expand=True, fill="both")
        button.bind("<Button-1>", click)

root.mainloop()
