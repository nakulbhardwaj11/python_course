import tkinter as tk
import random

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x400")
root.resizable(False, False)

# Choices
choices = ["Rock", "Paper", "Scissors"]

# ---------- Functions ----------
def play(user_choice):
    comp_choice = random.choice(choices)
    
    label_user.config(text=f"You chose: {user_choice}")
    label_comp.config(text=f"Computer chose: {comp_choice}")

    if user_choice == comp_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    label_result.config(text=result)

# ---------- UI Layout ----------

tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold")).pack(pady=20)

# Frame for buttons
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

# Buttons for each choice
btn_rock = tk.Button(frame_buttons, text="Rock", font=("Arial", 12), width=10, command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=10)

btn_paper = tk.Button(frame_buttons, text="Paper", font=("Arial", 12), width=10, command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=10)

btn_scissors = tk.Button(frame_buttons, text="Scissors", font=("Arial", 12), width=10, command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=10)

# Labels to show choices and result
label_user = tk.Label(root, text="", font=("Arial", 12))
label_user.pack(pady=10)

label_comp = tk.Label(root, text="", font=("Arial", 12))
label_comp.pack(pady=5)

label_result = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="blue")
label_result.pack(pady=20)

# Run the GUI app
root.mainloop()
