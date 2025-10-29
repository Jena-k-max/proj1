# password_generator_gui.py

import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password():
    length = int(length_entry.get())
    
    if length < 4:
        messagebox.showwarning("Warning", "Password length should be at least 4")
        return
    
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # Ensure at least one letter, digit, and symbol
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    if length > 3:
        all_chars = letters + digits + symbols
        password += [random.choice(all_chars) for _ in range(length - 3)]

    random.shuffle(password)
    password_entry.delete(0, tk.END)
    password_entry.insert(0, ''.join(password))

# GUI Setup
root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Password Length:").grid(row=0, column=0, padx=10, pady=10)
length_entry = tk.Entry(root)
length_entry.grid(row=0, column=1, padx=10, pady=10)
length_entry.insert(0, "12")

tk.Button(root, text="Generate Password", command=generate_password).grid(row=1, column=0, columnspan=2, pady=10)

password_entry = tk.Entry(root, width=30)
password_entry.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()
