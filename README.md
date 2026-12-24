# Monthly Expense Tracker

A lightweight Python command-line application for tracking personal expenses in SQLite, viewing monthly category totals, checking spending alerts, and plotting category spending charts with Matplotlib.

## Features

- **Add expenses** with category, amount, and date (`YYYY-MM-DD`, defaulting to today).
- **View all recorded expenses** stored in a local SQLite database.
- **Monthly summary** aggregated by category (`SELECT category, SUM(amount)`).
- **Spending chart** visualizing total spending per category with Matplotlib.
- **High-spending alerts** flagging any category exceeding ₹5,000.

## Repository Contents

- `expenses.py` — Interactive CLI menu and SQLite/Matplotlib logic.
- `expenses.db` — Sample SQLite database.

## Setup & Usage

1. Install Matplotlib:
   ```bash
   pip install matplotlib
   ```
2. Run the script:
   ```bash
   python expenses.py
   ```
   > **Note:** `expenses.py` currently opens `Monthly-Expenses-Tracker/expenses.db` (note the plural `Expenses`). Either run from a parent directory containing that folder path or update the `sqlite3.connect(...)` path in `expenses.py` to `expenses.db` when running from inside the repo.

## License

MIT License — see [LICENSE](./LICENSE).
