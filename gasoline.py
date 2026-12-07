import tkinter as tk
from tkinter import ttk

# Create a NEW window
fuel_window = tk.Toplevel(window)
fuel_window.title("Fuel Gauge")
fuel_window.geometry("500x400")
fuel_window.configure(bg="#17202A")

# Fuel title
fuel_title = tk.Label(
    fuel_window,
    text="FUEL LEVEL",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#17202A"
)
fuel_title.pack(pady=20)

# Fuel amount
fuel_amount = 75

fuel_label = tk.Label(
    fuel_window,
    text=f"{fuel_amount}%",
    font=("Arial", 40, "bold"),
    fg="white",
    bg="#17202A"
)
fuel_label.pack(pady=10)

# Fuel progress bar
fuel_bar = ttk.Progressbar(
    fuel_window,
    length=400,
    maximum=100,
    value=fuel_amount
)
fuel_bar.pack(pady=20)

# Fuel status
fuel_status = tk.Label(
    fuel_window,
    text="FUEL: GOOD",
    font=("Arial", 18),
    fg="white",
    bg="#17202A"
)
fuel_status.pack(pady=10)
