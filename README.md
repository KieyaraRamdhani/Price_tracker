# Item & Price Entry (Tkinter)

A small Python desktop app built with Tkinter that lets a user type in an item name and its price in a simple window.

## Features

- Simple GUI window built with Python's standard `tkinter` library
- Text field to enter an **item** name
- Text field to enter a **price**
- **Save** button that captures the entered values
- Confirmation message once the item and price are saved

## Requirements

- Python 3.8 or newer
- Tkinter (included with most Python installations)

To check that Tkinter is available, run:

```bash
python -m tkinter
```

A small test window should appear. On some Linux distributions you may need to install it first:

```bash
sudo apt install python3-tk
```

## Getting Started

1. Clone this repository:

   ```bash
   git clone https://github.com/KieyaraRamdhani/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Run the app:

   ```bash
   python main.py
   ```

   (Replace `main.py` with the name of your file.)

## How to Use

1. Type the name of the item into the **Item** field.
2. Type its cost into the **Price** field.
3. Click **Save**.
4. The item and price are saved and a confirmation message is shown.

## Project Structure

```
.
├── main.py      # Tkinter application
└── README.md
```

## How It Works

- `tk.Tk()` creates the main window.
- `tk.Label` and `tk.Entry` widgets display the field labels and collect user input.
- `tk.Button` triggers the save action, which reads the entries using `.get()`.
- `root.mainloop()` keeps the window open and listening for user actions.

## Ideas for Future Improvements

- Save items to a file (CSV or JSON) or a database
- Validate that the price is a number
- Display a running list of saved items with a total
- Add edit and delete options
- Clear the fields after saving

## Author

**Kieyara Ramdhani**
GitHub: [@KieyaraRamdhani](https://github.com/KieyaraRamdhani)

## License

This project is open source and available under the [MIT License](LICENSE).
