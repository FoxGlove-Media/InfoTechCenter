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
    fuel_amount = 20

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
        text="FUEL: GOOD" if fuel_amount > 50 else "FUEL: LOW" if fuel_amount > 20 else "FUEL: CRITICAL",
        font=("Arial", 18),
        fg="white",
        bg="#17202A"
    )
    fuel_status.pack(pady=10)


# =================================
# FUEL GAUGE
# =================================

fuel_amount = 20

fuel_frame = tk.Frame(
    window,
    bg="#263746",
    padx=20,
    pady=15
)
fuel_frame.pack(
    side="left",
    anchor="nw",
    padx=20,
    pady=20
)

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

# =================================
# GPS NAVIGATION FUNCTION
# =================================

def start_navigation():

    # Remove the low fuel warning
    warning_frame.destroy()

    # Create GPS panel on the right
    navigation_frame = tk.Frame(
        window,
        bg="#263746",
        padx=15,
        pady=15
    )

    navigation_frame.pack(
        side="right",
        anchor="ne",
        padx=20,
        pady=20
    )

    # GPS title
    gps_title = tk.Label(
        navigation_frame,
        text="GPS NAVIGATION",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#263746"
    )
    gps_title.pack(pady=10)

    # Map display
    gps_map = tk.Frame(
        navigation_frame,
        width=340,
        height=190,
        bg="#17202A"
    )

    gps_map.pack(pady=10)
    gps_map.pack_propagate(False)

    map_label = tk.Label(
        gps_map,
        text="GPS MAP\n\nWaiting for GPS location...",
        font=("Arial", 14),
        fg="white",
        bg="#17202A"
    )

    map_label.pack(expand=True)

    # Navigation status
    navigation_status = tk.Label(
        navigation_frame,
        text="Waiting for destination...",
        font=("Arial", 12),
        fg="#58D68D",
        bg="#263746"
    )

    navigation_status.pack(pady=10)

# =================================
# LOW FUEL WARNING
# =================================

def start_navigation():

    navigation_label.config(
        text="Navigation starting..."
    )


def dismiss_warning():

    warning_frame.pack_forget()


if fuel_amount <= 20:

    warning_frame = tk.Frame(
        window,
        bg="#263746",
        padx=20,
        pady=15
    )

    warning_frame.pack(pady=10)

    warning_title = tk.Label(
        warning_frame,
        text="LOW FUEL!",
        font=("Arial", 20, "bold"),
        fg="orange",
        bg="#263746"
    )
    warning_title.pack(pady=5)

    warning_message = tk.Label(
        warning_frame,
        text="Your fuel is getting low!",
        font=("Arial", 14),
        fg="white",
        bg="#263746"
    )
    warning_message.pack()

    station_label = tk.Label(
        warning_frame,
        text="NEAREST GAS STATION\nFinding nearby stations...",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#263746"
    )
    station_label.pack(pady=10)

    navigation_label = tk.Label(
        warning_frame,
        text="Start Navigation?",
        font=("Arial", 12),
        fg="white",
        bg="#263746"
    )
    navigation_label.pack(pady=5)

    # YES BUTTON
    yes_button = tk.Button(
        warning_frame,
        text="YES",
        font=("Arial", 12, "bold"),
        command=start_navigation
    )
    yes_button.pack(side="left", padx=15)

    # NO BUTTON
    no_button = tk.Button(
        warning_frame,
        text="NO",
        font=("Arial", 12, "bold"),
        command=dismiss_warning
    )
    no_button.pack(side="left", padx=15)



# RUN APPLICATION
window.mainloop()
