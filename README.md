# Expense Tracker CLI

A Python command-line app for recording expenses and reviewing spending. Add, list, and delete expenses, or see how much you spent overall and in each category.

## Run locally

Requires Python 3.10 or later and uses only the standard library. From the project directory, run:

```bash
python3 main.py
```

## Try it

1. Choose **1** and add an expense of `2500` in `Food` with the description `Lunch`.
2. Choose **1** again and add `1500` in `Transport` with the description `Bus fare`.
3. Choose **3** to see the total of `4000`. Choose **4** and enter `food` to see the category total of `2500`.
4. Choose **5** and enter the displayed ID for the transport expense. Choose **3** again to see the new total of `2500`.
5. Choose **6** to exit. Restart the app and choose **2** to see the saved lunch expense.

The expected totals assume an empty ledger at the start. Enter amounts as positive whole numbers in a consistent unit. Category searches ignore capitalization and surrounding spaces.

## Data and code

The app creates `expense.json` in the current directory on the first successful save and reloads it on startup. If the file contains malformed JSON or invalid records, startup stops and prints a message so you can inspect the file.

| File | Responsibility |
| --- | --- |
| `main.py` | Handles the menu and terminal input. |
| `expense_manager.py` | Manages expense records and calculates totals. |
| `file_operations.py` | Validates records and reads and writes the JSON ledger. |
