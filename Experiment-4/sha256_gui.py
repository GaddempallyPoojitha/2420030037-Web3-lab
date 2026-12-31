
import hashlib
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path


def hash_text():
    text = text_input.get("1.0", tk.END).strip()

    result = hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()

    text_result.delete("1.0", tk.END)
    text_result.insert(tk.END, result)


def hash_file():
    path = filedialog.askopenfilename()

    if not path:
        return

    h = hashlib.sha256()

    with open(path, "rb") as file:
        while chunk := file.read(65536):
            h.update(chunk)

    file_result.config(
        text="SHA-256:\n" + h.hexdigest()
    )


def check_answer():
    answer = quiz_answer.get()

    if answer == "256 bits":
        messagebox.showinfo("Result", "Correct answer!")
    else:
        messagebox.showwarning(
            "Result",
            "Incorrect. Try again!"
        )


root = tk.Tk()
root.title("SHA-256 Data Integrity Checker")
root.geometry("650x500")
root.configure(bg="#17152b")

title = tk.Label(
    root,
    text="SHA-256 DATA INTEGRITY CHECKER",
    font=("Arial", 18, "bold"),
    bg="#17152b",
    fg="white"
)
title.pack(pady=20)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=15, pady=15)

learn = tk.Frame(notebook, bg="#24213d")
text_tab = tk.Frame(notebook, bg="#24213d")
file_tab = tk.Frame(notebook, bg="#24213d")
quiz = tk.Frame(notebook, bg="#24213d")

notebook.add(learn, text="Learn")
notebook.add(text_tab, text="Hash Text")
notebook.add(file_tab, text="File Hash")
notebook.add(quiz, text="Skill Check")

tk.Label(
    learn,
    text="What is SHA-256?",
    font=("Arial", 16, "bold"),
    bg="#24213d",
    fg="white"
).pack(pady=20)

tk.Label(
    learn,
    text="SHA-256 is a cryptographic hash function.\n\n"
         "It generates a fixed 256-bit hash value.\n\n"
         "A small input change produces a very different hash.\n\n"
         "It is used to verify data integrity.",
    font=("Arial", 12),
    bg="#24213d",
    fg="white",
    justify="left"
).pack(pady=10)

tk.Label(
    text_tab,
    text="Enter text to generate SHA-256:",
    bg="#24213d",
    fg="white"
).pack(pady=10)

text_input = tk.Text(text_tab, height=4, width=60)
text_input.pack(pady=5)

tk.Button(
    text_tab,
    text="Generate Hash",
    command=hash_text
).pack(pady=10)

text_result = tk.Text(text_tab, height=4, width=60)
text_result.pack(pady=5)

tk.Label(
    file_tab,
    text="Select a file to calculate its SHA-256 hash.",
    bg="#24213d",
    fg="white"
).pack(pady=30)

tk.Button(
    file_tab,
    text="Choose File and Hash",
    command=hash_file
).pack(pady=10)

file_result = tk.Label(
    file_tab,
    text="",
    bg="#24213d",
    fg="white",
    wraplength=550
)
file_result.pack(pady=20)

tk.Label(
    quiz,
    text="What is the output size of SHA-256?",
    bg="#24213d",
    fg="white",
    font=("Arial", 13)
).pack(pady=30)

quiz_answer = tk.StringVar(value="")

for option in ["128 bits", "256 bits", "512 bits"]:
    tk.Radiobutton(
        quiz,
        text=option,
        variable=quiz_answer,
        value=option,
        bg="#24213d",
        fg="white",
        selectcolor="#393451"
    ).pack(anchor="w", padx=200, pady=5)

tk.Button(
    quiz,
    text="Submit Answer",
    command=check_answer
).pack(pady=20)

root.mainloop()
