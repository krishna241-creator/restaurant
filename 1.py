import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("restaurant")
root.geometry("400x400")

menu = {
    "pizza" : 10,
    "burger" : 5,
    "pasta" : 8,
    "salad" : 6
}

entries = {}

tk.Label(root, text="restaurant menu", font = ("Arial",16)).pack()

for item, price in menu.items():
    frame = tk.Frame()
    frame.pack()

    tk.Label(frame, text=f"{item}: ${price}").pack(side="left")
    e = tk.Entry(frame, width=5)
    e.pack(side="right")
    entries[item] = e
    
def order():
    total = 0
    text = ""

    for item, e in entries.items():
        q = e.get()
        if q.isdigit():
            q = int(q)
            cost = q * menu[item]
            if q > 0:
                text += f"{item} x {q} = ${cost}\n"
                total += cost

    if total >0:
        text += f"Total: ${total}"
        messagebox.showinfo("Order Summary", text)
    else:
        messagebox.showwarning("No Items Ordered", "Please enter a valid quantity for at least one item.")

order_btn = tk.Button(root, text="place order", command = order)
order_btn.pack(pady=20)

root.mainloop()