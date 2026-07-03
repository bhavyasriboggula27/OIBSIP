import tkinter as tk
from tkinter import messagebox
import random
import string

def copy_password():
    password = password_var.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

def generate_password():

    try:
        length = int(length_entry.get())

        if length < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters.")
            return

        chars = ""

        if upper_var.get():
            chars += string.ascii_uppercase

        if lower_var.get():
            chars += string.ascii_lowercase

        if number_var.get():
            chars += string.digits

        if symbol_var.get():
            chars += string.punctuation

        if chars == "":
            messagebox.showerror("Error", "Select at least one character type.")
            return

        password = ''.join(random.choice(chars) for _ in range(length))

        password_var.set(password)

        # Password Strength
        score = 0

        if upper_var.get():
            score += 1

        if lower_var.get():
            score += 1

        if number_var.get():
            score += 1

        if symbol_var.get():
            score += 1

        if length >= 12:
            score += 1

        if score <= 2:
            strength.config(text="Strength : Weak", fg="red")

        elif score <= 4:
            strength.config(text="Strength : Medium", fg="orange")

        else:
            strength.config(text="Strength : Strong", fg="green")

    except:
        messagebox.showerror("Error", "Enter a valid password length.")


root = tk.Tk()
root.title("Random Password Generator")
root.geometry("450x450")

title = tk.Label(root,
                 text="Random Password Generator",
                 font=("Arial",18,"bold"))
title.pack(pady=10)

tk.Label(root,text="Password Length").pack()

length_entry = tk.Entry(root)
length_entry.insert(0,"12")
length_entry.pack()

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(root,text="Uppercase",variable=upper_var).pack(anchor="w", padx=80)
tk.Checkbutton(root,text="Lowercase",variable=lower_var).pack(anchor="w", padx=80)
tk.Checkbutton(root,text="Numbers",variable=number_var).pack(anchor="w", padx=80)
tk.Checkbutton(root,text="Symbols",variable=symbol_var).pack(anchor="w", padx=80)

tk.Button(root,
          text="Generate Password",
          bg="green",
          fg="white",
          command=generate_password).pack(pady=15)

password_var = tk.StringVar()

password_entry = tk.Entry(root,
                          textvariable=password_var,
                          width=35,
                          font=("Arial",12))
password_entry.pack()

tk.Button(root,
          text="Copy Password",
          command=copy_password).pack(pady=10)

strength = tk.Label(root,
                    text="Strength : ",
                    font=("Arial",12,"bold"))
strength.pack(pady=10)

root.mainloop()