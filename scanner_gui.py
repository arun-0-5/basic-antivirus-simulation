import os
import hashlib
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

SIGNATURE_FILE = "signatures.txt"
QUARANTINE_FOLDER = "quarantine"


def load_signatures():
    if not os.path.exists(SIGNATURE_FILE):
        return set()
    with open(SIGNATURE_FILE, "r") as f:
        return {line.strip() for line in f if line.strip()}


def generate_hash(file_path):
    try:
        with open(file_path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except:
        return None


def scan_folder():
    folder = folder_path.get()

    if not folder:
        messagebox.showerror("Error", "Please select a folder")
        return

    signatures = load_signatures()

    if not os.path.exists(QUARANTINE_FOLDER):
        os.makedirs(QUARANTINE_FOLDER)

    output.delete(1.0, tk.END)
    total = 0
    infected = 0

    for root_dir, dirs, files in os.walk(folder):
        for file in files:
            total += 1
            path = os.path.join(root_dir, file)
            file_hash = generate_hash(path)

            if file_hash and file_hash in signatures:
                infected += 1
                output.insert(tk.END, f"[INFECTED] {file}\n")
                shutil.move(path, os.path.join(QUARANTINE_FOLDER, file))
            else:
                output.insert(tk.END, f"[SAFE] {file}\n")

    output.insert(tk.END, "\nScan Completed\n")
    output.insert(tk.END, f"Total Files: {total}\n")
    output.insert(tk.END, f"Infected Files: {infected}\n")


def browse():
    folder = filedialog.askdirectory()
    folder_path.set(folder)


# GUI Setup
root = tk.Tk()
root.title("Basic Antivirus Simulation")
root.geometry("600x500")

folder_path = tk.StringVar()

tk.Label(root, text="Basic Antivirus Scanner", font=("Arial", 16)).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Entry(frame, textvariable=folder_path, width=40).pack(side=tk.LEFT, padx=5)
tk.Button(frame, text="Browse", command=browse).pack(side=tk.LEFT)

tk.Button(root, text="Scan Now", command=scan_folder, bg="green", fg="white").pack(pady=10)

output = scrolledtext.ScrolledText(root, width=70, height=20)
output.pack(pady=10)

root.mainloop()