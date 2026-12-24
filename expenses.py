from pathlib import Path
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt

# Connect to database
DB_PATH = Path(__file__).resolve().parent / "expenses.db"
con = sqlite3.connect(DB_PATH)
cursor=con.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL,
    date TEXT
)
""")
con.commit()

#Add Expenses in the Database
def add_expense():
    category=input("Enter Category:")
    amount=float(input("Enter the Amount:"))
    date=input("Enter the date in form of (YYYY-MM-DD) or press Enter for today")

    if date=="":
        date=datetime.today().strftime('%Y-%m-%d')
    
    cursor.execute("INSERT INTO expenses (category,amount,date) VALUES(?,?,?)",(category,amount,date))
    
    con.commit()
    print("Expense Added!")

#For Display all the expenses
def view_expense():
    cursor.execute("SELECT * FROM expenses")
    rows=cursor.fetchall()

    for i in rows:
        print(i)

#Monthly summary for the expenses
def month_summary():
    month=input("Enter the month(YYYY-MM): ")
    cursor.execute("""SELECT category, SUM(amount) FROM expenses WHERE date LIKE ? GROUP BY CATEGORY""",(month + '%',))
    amt=cursor.fetchall()

    for category,total in amt:
        print(f"{category}: ₹{total}")

#Spending Trend
def show_graph():
    cursor.execute("""SELECT category, SUM(amount) FROM expenses GROUP BY CATEGORY""")
    data=cursor.fetchall()
    category=[i[0] for i in data]
    amt=[i[1] for i in data]

    plt.bar(category,amt)
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.show()

#Alerts
def alert():
    cursor.execute("""SELECT category, SUM(amount) FROM expenses GROUP BY CATEGORY""")
    data=cursor.fetchall()

    for category,total in data:
        if total>5000:
            print(f"High spending on {category}: ₹{total}")
        else:
            print("You are Good")

#Menu
def menu():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Show Graph")
        print("5. Check Alerts")
        print("6. Exit")

        choice=input("Enter your choice:")
        if  choice == '1':
            add_expense()
        elif choice == '2':
            view_expense()
        elif choice == '3':
            month_summary()
        elif choice == '4':
            show_graph()
        elif choice == '5':
            alert()
        elif choice == '6':
            break
        else:
            print("Invalid choice")

menu()
con.close()