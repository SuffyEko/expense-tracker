import file_operations


class InvalidIdError(ValueError):
    pass


def add_expense(filepath, expenses, amount, category, description):
    expense = {
        "id": max((record["id"] for record in expenses), default=0) + 1,
        "amount": amount,
        "category": category.strip().casefold(),
        "description": description.strip(),
    }

    file_operations.save_expense([*expenses, expense], filepath)
    expenses.append(expense)
    return True


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    print("\n=== Expenses ===")
    for expense in expenses:
        print(
            f"ID {expense['id']} | Amount: {expense['amount']} | "
            f"Category: {expense['category']} | {expense['description']}"
        )


def calculate_total_spending(expenses):
    return sum(expense["amount"] for expense in expenses)


def calculate_spending_by_category(expenses, category):
    category = category.strip().casefold()
    return sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].strip().casefold() == category
    )


def show_category_list(expenses):
    categories = sorted({
        expense["category"].strip().casefold()
        for expense in expenses
    })
    if categories:
        print("Categories:", ", ".join(categories))


def delete_expense(expenses, filepath, expense_id=None):
    if expense_id is None:
        try:
            expense_id = int(input("Enter expense ID: "))
        except ValueError as error:
            raise InvalidIdError("Enter a numeric expense ID.") from error

    remaining = [
        expense for expense in expenses if expense["id"] != expense_id
    ]
    if len(remaining) == len(expenses):
        return False

    file_operations.save_expense(remaining, filepath)
    expenses[:] = remaining
    return True


def show_menu():
    print(
        "\n=== Options Menu ===\n"
        "1. Add an expense\n"
        "2. View all expenses\n"
        "3. Show total spending\n"
        "4. Show spending by category\n"
        "5. Delete an expense\n"
        "6. Exit"
    )
