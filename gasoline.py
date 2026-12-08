import tkinter as tk
from tkinter import ttk

# MAIN WINDOW
window = tk.Tk()
window.title("Car Dashboard")
window.geometry("800x480")
window.configure(bg="#17202A")

# FUEL WINDOW FUNCTION
def open_fuel_window():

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

    # Fuel bar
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


# =================================
# FUEL GAUGE
# =================================

fuel_amount = 75

fuel_frame = tk.Frame(
    window,
    bg="#263746",
    padx=20,
    pady=15
)
fuel_frame.pack(pady=15)

# Fuel title
fuel_title = tk.Label(
    fuel_frame,
    text="FUEL LEVEL",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#263746"
)
fuel_title.pack()

# Fuel percentage
fuel_label = tk.Label(
    fuel_frame,
    text=f"{fuel_amount}%",
    font=("Arial", 32, "bold"),
    fg="white",
    bg="#263746"
)
fuel_label.pack(pady=5)

# Fuel bar
fuel_bar = ttk.Progressbar(
    fuel_frame,
    length=300,
    maximum=100,
    value=fuel_amount
)
fuel_bar.pack(pady=10)

# Fuel status
if fuel_amount > 50:
    status = "GOOD"
elif fuel_amount > 20:
    status = "LOW"
else:
    status = "CRITICAL"

fuel_status = tk.Label(
    fuel_frame,
    text=f"FUEL: {status}",
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#263746"
)
fuel_status.pack()

# =================================
# ESTIMATED MILES REMAINING
# =================================

tank_capacity = 15  # Gallons
miles_per_gallon = 30  # Average MPG

gallons_left = tank_capacity * (fuel_amount / 100)

miles_left = gallons_left * miles_per_gallon

miles_label = tk.Label(
    fuel_frame,
    text=f"ESTIMATED RANGE: {miles_left:.0f} MILES",
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#263746"
)
miles_label.pack(pady=10)


# RUN APPLICATION
window.mainloop()
