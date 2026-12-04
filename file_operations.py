import json


def load_expenses(filepath):
    try:
        with open(filepath, encoding="utf-8") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError(f"{filepath} does not contain valid JSON.") from error

    if not validate_file(expenses):
        raise ValueError(f"{filepath} contains invalid expense records.")

    return expenses


def save_expense(expenses, filepath):
    if not validate_file(expenses):
        raise ValueError("Cannot save invalid expense records.")

    contents = json.dumps(expenses, indent=4) + "\n"
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(contents)


def validate_file(data: object) -> bool:
    if not isinstance(data, list):
        return False

    required_keys = {"id", "amount", "category", "description"}
    seen_ids = set()

    for expense in data:
        if not isinstance(expense, dict) or expense.keys() != required_keys:
            return False

        expense_id = expense["id"]
        if type(expense_id) is not int or expense_id <= 0:
            return False
        if expense_id in seen_ids:
            return False
        seen_ids.add(expense_id)

        amount = expense["amount"]
        if type(amount) is not int or amount <= 0:
            return False

        for field in ("category", "description"):
            value = expense[field]
            if not isinstance(value, str) or not value.strip():
                return False

    return True
