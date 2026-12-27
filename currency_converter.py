"""
Sure! Below is a simple Python program for a currency converter. This program uses exchange rates stored in a dictionary, but in a real-world application, you might want to fetch real-time exchange rates from an API.

python
"""
def get_exchange_rates():
    # Hardcoded exchange rates for simplicity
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
    # Convert the amount to USD first, then to the target currency
    if from_currency != 'USD':
        amount = amount / rates[from_currency]
    return amount * rates[to_currency]

def main():
    rates = get_exchange_rates()
    print("Available currencies:", ', '.join(rates.keys()))

    try:
        amount = float(input("Enter the amount to convert: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    from_currency = input("Enter the currency code to convert from (e.g., USD, EUR): ").upper()
    to_currency = input("Enter the currency code to convert to (e.g., USD, EUR): ").upper()

    if from_currency not in rates or to_currency not in rates:
        print("Error: Invalid currency code.")
        return

    converted_amount = convert_currency(amount, from_currency, to_currency, rates)
    print(f"{amount} {from_currency} is equal to {converted_amount:.2f} {to_currency}")

if __name__ == "__main__":
    main()

"""
### How to run the program

1. Copy the code into a file named currency_converter.py.
2. Open a terminal or command prompt.
3. Navigate to the directory where you saved currency_converter.py.
4. Run the program using the command: python currency_converter.py.
5. Follow the prompts to enter the amount and currency codes for conversion.

This program is a simple example and can be extended with more features like fetching real-time exchange rates from an API, handling more currencies, or improving the user interface.
"""
