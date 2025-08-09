import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x400")
root.resizable(False, False)

# Global variable to store input
expression = ""

# Entry field to display input and result
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
entry.pack(pady=20, padx=10, fill=tk.X)

# Function to update expression
def press(num):
    global expression
    expression += str(num)
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

# Function to evaluate result
def equal():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result  # You can continue calculations
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
        expression = ""

# Function to clear entry
def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

# ---------- Buttons Layout ----------

buttons_frame = tk.Frame(root)
buttons_frame.pack()

# Button labels
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('C', '0', '=', '+')
]

# Create buttons dynamically
for row_values in buttons:
    row = tk.Frame(buttons_frame)
    row.pack(expand=True, fill='both')
    for char in row_values:
        btn = tk.Button(
            row,
            text=char,
            font=("Arial", 18),
            relief="ridge",
            borderwidth=2,
            command=lambda c=char: press(c) if c not in ['C', '='] else (clear() if c == 'C' else equal())
        )
        btn.pack(side='left', expand=True, fill='both')

# Run the GUI loop
root.mainloop()
