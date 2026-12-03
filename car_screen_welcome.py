import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Car Dashboard")
window.geometry("800x480")
window.configure(bg="#17202A")

# Welcome heading
welcome = tk.Label(
    window,
    text="================================\n"
         "       WELCOME ABOARD!\n"
         "================================",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#17202A"
)
welcome.pack(pady=15)

# Welcome message
message = tk.Label(
    window,
    text="Hello, passenger!",
    font=("Arial", 18),
    fg="white",
    bg="#17202A"
)
message.pack(pady=5)

# Ask for passenger's name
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

# Ask for destination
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

# Function to start the trip
def start_trip():

    name = name_entry.get().strip()
    destination = destination_entry.get().strip()

    if not name or not destination:
        result.config(
            text="Please enter your name and destination!",
            fg="#F39C12"
        )
        return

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
button.pack(pady=15)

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

# Keep the window running
window.mainloop()