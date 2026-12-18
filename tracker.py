# Project: Expense Tracker - Installment 6 & 7
# Author: Rose Anne B. Roquino
# Description: An interactive menu for an expense tracker.

def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu options."""
    print("\nMAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("-" * 40)
    print(f"Made by: Rose Anne B. Roquino  |  Installment 6 & 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask the user to enter a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from the CSV file."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split(",")

                try:
                    item = parts[0]
                    amount = float(parts[1])
                    category = parts[2]

                    expense = {
                        "item": item,
                        "amount": amount,
                        "category": category
                    }

                    expenses.append(expense)

                except (ValueError, IndexError):
                    print("  Invalid expense record skipped.")

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    except OSError:
        print("Unable to read the expense file.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    try:
        with open("expenses.csv", "w") as file:
            for expense in expenses:
                file.write(
                    f"{expense['item']},"
                    f"{expense['amount']},"
                    f"{expense['category']}\n"
                )

    except OSError:
        print("Unable to save expenses.")


def add_expense(expenses):
    """Ask for expense details and add them to the records."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("  " + size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f"  {number}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    count = len(expenses)
    subtotal = 0

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%): ${tax:.2f}")
    print(f"  Grand total:  ${total:.2f}")

    if total > budget:
        difference = total - budget
        print(f"  Over budget by ${difference:.2f}!")
    elif total > budget * 0.90:
        left = budget - total
        print(f"  Careful: only ${left:.2f} left.")
    else:
        left = budget - total
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the main expense tracker program."""

    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print("Welcome, " + name + "!")

    choice = ""

    while choice != "4":
        print_menu()

        choice = input("\nChoose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print("Goodbye, " + name + "!")
            print_footer("Rose Anne B. Roquino")

        else:
            print("Please choose 1, 2, 3 or 4.")


main()