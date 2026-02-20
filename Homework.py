import tkinter as tk
from tkinter import ttk

def check_password_strength(password):
    length = len(password)
    if length == 0:
        return ""
    elif length < 6:
        return "Weak"
    elif 6 <= length <= 8:
        return "Medium"
    elif 9 <= length <= 12:
        return "Strong"
    else:
        return "Very Strong"

def update_strength_label(event=None):
    password = password_entry.get()
    strength = check_password_strength(password)
    strength_label.config(text=f"Strength: {strength}", fg=get_color_for_strength(strength))

def get_color_for_strength(strength):
    if strength == "Weak":
        return "red"
    elif strength == "Medium":
        return "yellow"
    elif strength == "Strong":
        return "light green"
    elif strength == "Very Strong":
        return "dark green"
    else:
        return "black"

root = tk.Tk()
root.title("Password Strength Checker App")
root.geometry("400x400")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding="15")
main_frame.pack(expand=True, fill='both')

password_label = ttk.Label(main_frame, text="Enter Password:")
password_label.pack(pady=(0, 5), anchor='w')

password_entry = ttk.Entry(main_frame, show="*", width=30)
password_entry.pack(pady=(0, 10), fill='x')
password_entry.bind("<KeyRelease>", update_strength_label)

strength_label = ttk.Label(main_frame, text="Strength: ", font=('Arial', 10, 'bold'))
strength_label.pack(anchor='w')

update_strength_label()

root.mainloop()
