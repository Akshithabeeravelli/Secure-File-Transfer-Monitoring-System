import tkinter as tk
from tkinter import messagebox

def generate_alert(message):
    print("ALERT:", message)

    root = tk.Tk()
    root.withdraw()  # hide main window
    messagebox.showwarning("Security Alert", message)
    root.destroy()