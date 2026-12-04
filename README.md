# Expense Tracker CLI

A Python command-line app for recording expenses and reviewing spending. Add, list, and delete expenses, or see how much you spent overall and in each category.

## Run locally

Requires Python 3.10 or later and uses only the standard library. From the project directory, run:

```bash
python3 main.py
```

## Try it with a demo ledger

From the project directory, run the command below. It uses `demo-expenses.json` so you can try the app with a separate ledger. The expected results assume that this demo file is new. If you’ve already used it, choose a new filename in the command.

```bash
python3 -B -c 'from main import main; main("demo-expenses.json")'
```

When the menu appears, follow these steps. Press **Enter** after each value. The app asks for the amount, category, and description on separate lines.

| Step | Menu option | What to type at the next prompts | Expected result |
| --- | --- | --- | --- |
| 1 | `1` — Add an expense | Amount `2500`, category `Food`, description `Lunch` | `Expense added.` |
| 2 | `1` — Add an expense | Amount `1500`, category `Transport`, description `Bus fare` | `Expense added.` |
| 3 | `2` — View all expenses | | Lunch appears as ID `1` and Bus fare as ID `2`. |
| 4 | `3` — Show total spending | | `Total spending: 4000` |
| 5 | `4` — Show spending by category | Category `food` | `Total for food: 2500` |
| 6 | `5` — Delete an expense | Expense ID `2` | `Expense deleted.` |
| 7 | `3` — Show total spending | | `Total spending: 2500` |
| 8 | `6` — Exit | | The app closes. |

Run the same demo command again and choose `2`. You should see Lunch still saved under ID `1`.

Enter amounts as positive whole numbers in a consistent unit. Category searches ignore capitalization and surrounding spaces.

## Data and code

The app creates `expense.json` in the current directory on the first successful save and reloads it on startup. If the file contains malformed JSON or invalid records, startup stops and prints a message so you can inspect the file.

| File | Responsibility |
| --- | --- |
| `main.py` | Handles the menu and terminal input. |
| `expense_manager.py` | Manages expense records and calculates totals. |
| `file_operations.py` | Validates records and reads and writes the JSON ledger. |
