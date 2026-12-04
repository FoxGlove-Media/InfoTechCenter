
import tkinter as tk
from datetime import datetime

# Create the main window
window = tk.Tk()
window.title("Car Dashboard")
window.geometry("800x480")
window.configure(bg="#17202A")

# =================================
# LIVE DATE AND TIME
# =================================

date_label = tk.Label(
    window,
    text="",
    font=("Arial", 14),
    fg="white",
    bg="#17202A"
)
date_label.pack(pady=3)

time_label = tk.Label(
    window,
    text="",
    font=("Arial", 20, "bold"),
    fg="#58D68D",
    bg="#17202A"
)
time_label.pack(pady=3)

# Update date and time every second
def update_clock():
    now = datetime.now()

    date_label.config(
        text=now.strftime("%A, %B %d, %Y")
    )

    time_label.config(
        text=now.strftime("%I:%M:%S %p")
    )

    window.after(1000, update_clock)

update_clock()

# =================================
# WELCOME HEADING
# =================================

welcome = tk.Label(
    window,
    text="================================\n"
         "       WELCOME ABOARD!\n"
         "================================",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#17202A"
)
welcome.pack(pady=10)

# Welcome message
message = tk.Label(
    window,
    text="Hello, passenger!",
    font=("Arial", 18),
    fg="white",
    bg="#17202A"
)
message.pack(pady=5)

# =================================
# PASSENGER NAME
# =================================

name_label = tk.Label(
    window,
    text="What is your name?",
    font=("Arial", 16),
    fg="white",
    bg="#17202A"
)
name_label.pack()

name_entry = tk.Entry(
    window,
    font=("Arial", 16),
    justify="center"
)
name_entry.pack(pady=5)

# =================================
# DESTINATION
# =================================

destination_label = tk.Label(
    window,
    text="Where are we going today?",
    font=("Arial", 16),
    fg="white",
    bg="#17202A"
)
destination_label.pack(pady=5)

destination_entry = tk.Entry(
    window,
    font=("Arial", 16),
    justify="center"
)
destination_entry.pack(pady=5)

# =================================
# START TRIP FUNCTION
# =================================

def start_trip():

    name = name_entry.get().strip()
    destination = destination_entry.get().strip()

    if not name or not destination:
        result.config(
            text="Please enter your name and destination!",
            fg="#F39C12"
        )
        return

    # Remove the original welcome message
    message.destroy()

    # Remove the name question and textbox
    name_label.destroy()
    name_entry.destroy()

    # Remove the destination question and textbox
    destination_label.destroy()
    destination_entry.destroy()

    # Remove the START JOURNEY button
    button.destroy()

    # Display passenger welcome
    result.config(
        text=f"Hello, {name}!\n"
             f"We are happy to have you riding with us, {name}!\n"
             f"We're excited to take you to {destination}!\n\n"
             "Please buckle up, sit back, relax,\n"
             "and enjoy the ride!\n\n"
             "HAVE A GREAT TRIP!",
        fg="#58D68D"
    )

# Start button
button = tk.Button(
    window,
    text="START JOURNEY",
    font=("Arial", 16, "bold"),
    command=start_trip,
    bg="#2980B9",
    fg="white"
)
button.pack(pady=10)

# Display passenger welcome
result = tk.Label(
    window,
    text="",
    font=("Arial", 13),
    fg="#58D68D",
    bg="#17202A",
    justify="center"
)
result.pack(pady=5)

# =================================
# EXIT BUTTON
# =================================

exit_button = tk.Button(
    window,
    text="EXIT",
    font=("Arial", 12, "bold"),
    command=window.destroy,
    bg="#C0392B",
    fg="white",
    width=10
)
exit_button.pack(pady=5)

# =================================
# KEEP WINDOW RUNNING
# =================================

window.mainloop()
