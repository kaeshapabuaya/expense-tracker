# project + installment tracker.py 
# Author: KAESHA C. PABUAYA
# Laboratory Activity 6 in Advanced Programming

def print_banner():
    """Print the title banner."""
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("       Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit\n")


def print_footer(name):
    """Print the goodbye message and the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Kaesha C. Pabuaya  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message that describes how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add its record to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Print every expense as a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")

    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, the totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${grand_total}")

    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget}!")
    elif grand_total > budget * 0.90:
        print(f"  Careful: only ${budget - grand_total} left.")
    else:
        print(f"  Within budget. ${budget - grand_total} left.")


def main():
    """Run the expense tracker."""
    expenses = []

    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
