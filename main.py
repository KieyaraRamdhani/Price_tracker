import tkinter as tk

# Enter item and price
item = input("Enter an item: ")
price = float(input("Enter the price of the item: "))

#button to save the item and price
root = tk.Tk()
save_button = tk.Button(root, text="Save", command=lambda: print(item, price))
save_button.pack()
root.mainloop()

