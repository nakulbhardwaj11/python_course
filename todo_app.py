import tkinter as tk
from tkinter import messagebox, filedialog

# Create main window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x500")
root.resizable(False, False)

# ---------- Functions ----------

def add_task():
    task = entry_task.get()
    if task.strip():
        listbox_tasks.insert(tk.END, task)
        entry_task.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def delete_task():
    selected = listbox_tasks.curselection()
    if selected:
        listbox_tasks.delete(selected[0])
    else:
        messagebox.showwarning("Warning", "No task selected!")

def save_tasks():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                    filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, 'w') as file:
            tasks = listbox_tasks.get(0, tk.END)
            for task in tasks:
                file.write(task + '\n')
        messagebox.showinfo("Saved", "Tasks saved successfully!")

def load_tasks():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        listbox_tasks.delete(0, tk.END)
        with open(file_path, 'r') as file:
            for line in file:
                listbox_tasks.insert(tk.END, line.strip())

# ---------- UI Layout ----------

# Entry widget for new task
entry_task = tk.Entry(root, font=("Arial", 14))
entry_task.pack(pady=10, padx=10, fill=tk.X)

# Add Task Button
btn_add = tk.Button(root, text="Add Task", command=add_task, bg="#4CAF50", fg="white", font=("Arial", 12))
btn_add.pack(pady=5)

# Listbox for displaying tasks
listbox_tasks = tk.Listbox(root, height=15, font=("Arial", 12), selectbackground="#a6a6a6")
listbox_tasks.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

# Delete Task Button
btn_delete = tk.Button(root, text="Delete Selected", command=delete_task, bg="#f44336", fg="white", font=("Arial", 12))
btn_delete.pack(pady=5)

# Save & Load Buttons
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_save = tk.Button(frame_buttons, text="Save Tasks", command=save_tasks, bg="#2196F3", fg="white", font=("Arial", 12))
btn_save.pack(side=tk.LEFT, padx=10)

btn_load = tk.Button(frame_buttons, text="Load Tasks", command=load_tasks, bg="#FF9800", fg="white", font=("Arial", 12))
btn_load.pack(side=tk.RIGHT, padx=10)

# Run the app
root.mainloop()

