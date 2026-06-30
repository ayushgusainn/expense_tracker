import sqlite3
conn = sqlite3.connect("expense.db")

cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS expense(id INTEGER PRIMARY KEY AUTOINCREMENT, description TEXT, amount REAL, category TEXT)")

conn.commit()

def add_expense():
    description = input("Enter description: ")
    amount = input("Enter amount: ")
    category = input("Enter category: ")

    cursor.execute("INSERT INTO expense(description, amount , category) VALUES (?,?,?)",(description,amount, category))

    conn.commit()
    print("Expense added!")

def view_expense():
    cursor.execute("SELECT * FROM expense")

    rows= cursor.fetchall()

    if len(rows)==0:
        print("No expense yet.")
    else:
        print("\n--- All Expenses ---")
        for row in rows:
             print(row[0], "|", row[1], "|", row[2], "|", row[3])

def delete_expense():
    view_expense()
    expense_id = input("Enter the id to delete: ")

    cursor.execute("DELETE FROM expense WHERE id = ?", (expense_id,))

    conn.commit()
    print("Expense deleted!")

def update_expense():
    view_expense()

    expense_id = input("Enter the id to update: ")

    new_description = input("Enter new description:")
    new_amount = input("Enter new amount: ")
    new_category = input("Enter new category: ")

    cursor.execute("UPDATE expense SET description= ? , amount = ?, category=? WHERE id= ?",(new_description,new_amount, new_category, expense_id))

    conn.commit()
    print("Expense Updated!")



while True:
    print("\n--- Expense Tracker ---")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Update expense")
    print("4. Delete expense")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")


    if choice == "1":
        add_expense()
    elif choice == "2":
      view_expense()
    elif choice == "3":
        update_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")


