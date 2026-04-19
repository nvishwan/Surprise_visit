import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("I'm Sorry ❤️")
root.geometry("420x350")

# Step 1: Apology screen
def show_apology():
    for widget in root.winfo_children():
        widget.destroy()

    label = tk.Label(
        root,
        text="I messed up. I know it.\nEven my WiFi feels disconnected without you. 📶💔\n\nWill you forgive me? ❤️",
        font=("Arial", 13),
        justify="center"
    )
    label.pack(pady=20)

    yes_btn = tk.Button(root, text="Yes 😊", width=15, command=show_trip_options)
    yes_btn.pack(pady=10)

    no_btn = tk.Button(root, text="Not yet 😔", width=15, command=not_yet)
    no_btn.pack(pady=10)

no_count = 0
no_messages = [
    ("Still no? 😢", "Okay okay... but my heart is crying right now 😭"),
    ("Really?? 😱", "Even my inner soul thinks you should forgive me.\nAnd it judges everyone."),
    ("Come onnnn 🥺", "I googled 'how to be better '\nand got 4,20,000 results. I read all of them. 📚"),
    ("PLEASE 😩", "I tried to stay mad at myself\nbut even I felt bad for me. 😔"),
    ("Last chance... 😏", "Fine. I'm going on the trip alone.\nTo a place with no good food or views.\nTo suffer. For you. 🌵"),
    ("Okay you win 🏳️", "I give up trying to be funny.\nJust know I'm really truly sorry. ❤️\n...now please click Yes 👉"),
]

def not_yet():
    global no_count
    title, msg = no_messages[min(no_count, len(no_messages) - 1)]
    messagebox.showinfo(title, msg)
    no_count += 1

# Step 2: Trip selection
def show_trip_options():
    for widget in root.winfo_children():
        widget.destroy()

    label = tk.Label(
        root,
        text="Let me make it up to you 💕\nPick our trip:",
        font=("Arial", 14),
        justify="center"
    )
    label.pack(pady=15)

    tk.Button(root, text="Mount Abu 🏞️", width=25,
              command=lambda: confirm_trip("Mount Abu")).pack(pady=5)

    tk.Button(root, text="Mussoorie 🌄", width=25,
              command=lambda: confirm_trip("Mussoorie")).pack(pady=5)

    tk.Button(root, text="Goa 🏖️", width=25,
              command=lambda: confirm_trip("Goa")).pack(pady=5)

    tk.Button(root, text="Diu & Daman 🌊", width=25,
              command=lambda: confirm_trip("Diu & Daman")).pack(pady=5)


# Step 3: Confirmation
def confirm_trip(choice):
    messagebox.showinfo("Yay ❤️", f"Trip to {choice} it is! I love you ❤️")

# Run app
show_apology()
root.mainloop()