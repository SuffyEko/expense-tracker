import expense_manager
import file_operations


def read_amount():
    while True:
        try:
            amount = int(input("Amount: "))
        except ValueError:
            print("Enter a positive whole number.")
            continue

        if amount > 0:
            return amount
        print("Enter a positive whole number.")


def read_required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank.")


def run_menu(filepath, expenses):
    while True:
        expense_manager.show_menu()
        selection = input("Select an option: ").strip()

        try:
            match selection:
                case "1":
                    amount = read_amount()
                    category = read_required("Category: ")
                    description = read_required("Description: ")
                    expense_manager.add_expense(
                        filepath, expenses, amount, category, description
                    )
                    print("Expense added.")

                case "2":
                    expense_manager.view_expenses(expenses)

                case "3":
                    total = expense_manager.calculate_total_spending(expenses)
                    print(f"Total spending: {total}")

                case "4":
                    expense_manager.show_category_list(expenses)
                    category = read_required("Choose a category: ")
                    total = expense_manager.calculate_spending_by_category(
                        expenses, category
                    )
                    print(f"Total for {category}: {total}")

                case "5":
                    expense_manager.view_expenses(expenses)
                    if not expenses:
                        continue

                    try:
                        expense_id = int(input("Enter expense ID: "))
                    except ValueError:
                        print("Enter a numeric expense ID.")
                        continue

                    if expense_manager.delete_expense(expenses, filepath, expense_id):
                        print("Expense deleted.")
                    else:
                        print(f"No expense found with ID {expense_id}.")

                case "6":
                    return

                case _:
                    print("Choose an option from 1 to 6.")

        except OSError as error:
            print(f"Could not save expenses: {error}")


def main(filepath="expense.json"):
    try:
        expenses = file_operations.load_expenses(filepath)
    except (OSError, ValueError) as error:
        print(f"Could not load expenses: {error}")
        return 1

    try:
        run_menu(filepath, expenses)
    except (EOFError, KeyboardInterrupt):
        print()

    return 0


if __name__ == "__main__":
    main()
