import tkinter as tk

# Enter item and price


# allowing user to enter item and price on a tkinter window

root = tk.Tk()
item_label = tk.Label(root, text="Item:")
item_label.pack()
item_entry = tk.Entry(root)
item_entry.pack()
price_label = tk.Label(root, text="Price:")
price_label.pack()
price_entry = tk.Entry(root)
price_entry.pack()


#button to save the item and price
root = tk.Tk()
save_button = tk.Button(root, text="Save", command=lambda: print(item_entry.get(), price_entry.get()))
save_button.pack()
root.mainloop()

