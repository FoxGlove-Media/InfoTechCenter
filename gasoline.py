
import tkinter as tk
from tkinter import ttk
import sys
sys.path.insert(0, r".\packages")

import tkintermapview
# =================================
# MAIN WINDOW
# =================================

window = tk.Tk()
window.title("Car Dashboard")
window.geometry("800x480")
window.configure(bg="#17202A")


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
    length=200,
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
    fg="orange" if fuel_amount <= 20 else "white",
    bg="#263746"
)
fuel_status.pack()

# =================================
# ESTIMATED MILES REMAINING
# =================================

tank_capacity = 15
miles_per_gallon = 30

gallons_left = tank_capacity * (fuel_amount / 100)

miles_left = gallons_left * miles_per_gallon

miles_label = tk.Label(
    fuel_frame,
    text=f"ESTIMATED RANGE:\n{miles_left:.0f} MILES",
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
        padx=10,
        pady=8
    )

    navigation_frame.pack(
        side="right",
        anchor="ne",
        padx=10,
        pady=10
    )

    # GPS title
    gps_title = tk.Label(
        navigation_frame,
        text="INFO TECH CENTER GPS NAVIGATION",
        font=("Arial", 13, "bold"),
        fg="#85D6FF",
        bg="#263746"
    )
    gps_title.pack(pady=3)

    # INTERACTIVE MAP
    map_widget = tkintermapview.TkinterMapView(
        navigation_frame,
        width=400,
        height=245,
        corner_radius=0
    )

    map_widget.pack(pady=3)

    # Temporary demonstration location: Chicago
    vehicle_lat = 41.8781
    vehicle_lon = -87.6298

    map_widget.set_position(vehicle_lat, vehicle_lon)
    map_widget.set_zoom(13)

    # DEMONSTRATION GAS STATION MARKERS
    map_widget.set_marker(
        41.8840, -87.6400,
        text="Demo Gas Station 1"
    )

    map_widget.set_marker(
        41.8720, -87.6200,
        text="Demo Gas Station 2"
    )

    map_widget.set_marker(
        41.8900, -87.6150,
        text="Demo Gas Station 3"
    )

    # MAP CONTROL BUTTONS
    controls_frame = tk.Frame(
        navigation_frame,
        bg="#263746"
    )
    controls_frame.pack(pady=4)

    zoom_in_button = tk.Button(
        controls_frame,
        text="ZOOM +",
        font=("Arial", 9, "bold"),
        bg="#2980B9",
        fg="white",
        command=lambda: map_widget.set_zoom(
            map_widget.zoom + 1
        )
    )
    zoom_in_button.pack(side="left", padx=4)

    zoom_out_button = tk.Button(
        controls_frame,
        text="ZOOM -",
        font=("Arial", 9, "bold"),
        bg="#2980B9",
        fg="white",
        command=lambda: map_widget.set_zoom(
            map_widget.zoom - 1
        )
    )
    zoom_out_button.pack(side="left", padx=4)

    return_button = tk.Button(
        controls_frame,
        text="RETURN TO VEHICLE",
        font=("Arial", 9, "bold"),
        bg="#27AE60",
        fg="white",
        command=lambda: map_widget.set_position(
            vehicle_lat, vehicle_lon
        )
    )
    return_button.pack(side="left", padx=4)

    # GAS STATION LIST
    station_list_frame = tk.Frame(
        navigation_frame,
        bg="#263746"
    )
    station_list_frame.pack(fill="x", pady=3)

    station_heading = tk.Label(
        station_list_frame,
        text="NEARBY GAS STATIONS",
        font=("Arial", 11, "bold"),
        fg="#85D6FF",
        bg="#263746"
    )
    station_heading.pack()

    station_list = tk.Label(
        station_list_frame,
        text=(
            "Demo Gas Station 1\n"
            "Demo Gas Station 2\n"
            "Demo Gas Station 3"
        ),
        font=("Arial", 9),
        fg="white",
        bg="#263746",
        justify="left"
    )
    station_list.pack()

    # Navigation status
    navigation_status = tk.Label(
        navigation_frame,
        text="MAP CONNECTED",
        font=("Arial", 9, "bold"),
        fg="#58D68D",
        bg="#263746"
    )
    navigation_status.pack(pady=2)

# =================================
# DISMISS LOW FUEL WARNING
# =================================

def dismiss_warning():

    warning_frame.destroy()


# =================================
# LOW FUEL WARNING
# =================================

if fuel_amount <= 20:

    warning_frame = tk.Frame(
        window,
        bg="#263746",
        padx=20,
        pady=15
    )

    warning_frame.pack(
        side="right",
        anchor="ne",
        padx=20,
        pady=20
    )

    # Warning title
    warning_title = tk.Label(
        warning_frame,
        text="LOW FUEL!",
        font=("Arial", 20, "bold"),
        fg="orange",
        bg="#263746"
    )

    warning_title.pack(pady=5)

    # Warning message
    warning_message = tk.Label(
        warning_frame,
        text="Your fuel is getting low!",
        font=("Arial", 14),
        fg="white",
        bg="#263746"
    )

    warning_message.pack()

    # Gas station information
    station_label = tk.Label(
        warning_frame,
        text="NEAREST GAS STATION\nWaiting for location...",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#263746"
    )

    station_label.pack(pady=10)

    # Navigation question
    navigation_label = tk.Label(
        warning_frame,
        text="Start Navigation?",
        font=("Arial", 12),
        fg="white",
        bg="#263746"
    )

    navigation_label.pack(pady=10)

    # YES BUTTON
    yes_button = tk.Button(
        warning_frame,
        text="YES",
        font=("Arial", 12, "bold"),
        bg="#27AE60",
        fg="white",
        command=start_navigation
    )

    yes_button.pack(side="left", padx=15)

    # NO BUTTON
    no_button = tk.Button(
        warning_frame,
        text="NO",
        font=("Arial", 12, "bold"),
        bg="#C0392B",
        fg="white",
        command=dismiss_warning
    )

    no_button.pack(side="left", padx=15)


# =================================
# RUN APPLICATION
# =================================

window.mainloop()