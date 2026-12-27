import tkinter as tk
from tkinter import ttk

def get_exchange_rates():
    return {
        'USD': 1.0,  # Base currency
        'EUR': 0.85,
        'GBP': 0.75,
        'INR': 73.5,
        'AUD': 1.35,
        'CAD': 1.25,
        'JPY': 110.0,
        'CNY': 6.45,
    }

def convert_currency(amount, from_currency, to_currency, rates):
    if from_currency != 'USD':
        amount = amount / rates[from_currency]
    return amount * rates[to_currency]

def on_convert():
    try:
        amount = float(amount_entry.get())
        from_currency = from_currency_var.get()
        to_currency = to_currency_var.get()
        if from_currency not in rates or to_currency not in rates:
            result_label.config(text="Error: Invalid currency code.")
            return
        converted_amount = convert_currency(amount, from_currency, to_currency, rates)
        result_label.config(text=f"{amount:.2f} {from_currency} is equal to {converted_amount:.2f} {to_currency}")
    except ValueError:
        result_label.config(text="Error: Please enter a valid number.")

# Initialize exchange rates
rates = get_exchange_rates()

# Create the main window
root = tk.Tk()
root.title("Currency Converter")

# Create and place the widgets
ttk.Label(root, text="Amount:").grid(column=0, row=0, padx=10, pady=5)
amount_entry = ttk.Entry(root)
amount_entry.grid(column=1, row=0, padx=10, pady=5)

ttk.Label(root, text="From:").grid(column=0, row=1, padx=10, pady=5)
from_currency_var = tk.StringVar()
from_currency_combobox = ttk.Combobox(root, textvariable=from_currency_var, values=list(rates.keys()))
from_currency_combobox.grid(column=1, row=1, padx=10, pady=5)
from_currency_combobox.current(0)  # Set default value

ttk.Label(root, text="To:").grid(column=0, row=2, padx=10, pady=5)
to_currency_var = tk.StringVar()
to_currency_combobox = ttk.Combobox(root, textvariable=to_currency_var, values=list(rates.keys()))
to_currency_combobox.grid(column=1, row=2, padx=10, pady=5)
to_currency_combobox.current(1)  # Set default value

convert_button = ttk.Button(root, text="Convert", command=on_convert)
convert_button.grid(column=0, row=3, columnspan=2, padx=10, pady=10)

result_label = ttk.Label(root, text="")
result_label.grid(column=0, row=4, columnspan=2, padx=10, pady=10)

# Start the GUI event loop
root.mainloop()

