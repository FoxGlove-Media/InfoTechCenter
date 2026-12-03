
import tkinter as tk

window = tk.Tk()

window.title("Testing My Car Screen")
window.geometry("500x300")
window.configure(bg="black")

message = tk.Label(
    window,
    text="MY CAR SCREEN WORKS!",
    font=("Arial", 24),
    fg="white",
    bg="black"
)

message.pack(pady=100)

window.mainloop()
