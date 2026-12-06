import sqlite3

from helper import print_table

from datetime import date, datetime

conn = sqlite3.connect('expenses.db')

cur = conn.cursor()

print("Database connection successful!")

cur.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        amount REAL NOT NULL
    )
''')

conn.commit()

def add_expense():
    dt = input("Date (YYYY-MM-DD) [Enter for today]: ").strip()

    if not dt:
        dt = date.today().isoformat()
    else:
        try:
            datetime.strptime(dt, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return

    cat = input("Category: ")
    desc = input("Short description: ")
    
    try:
        amt = float(input("Amount (in $): "))
        if amt <= 0:
            print("Amount must be more than zero")
            return
    except ValueError:
        print("Invalid amount")
        return

    cur.execute("INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
                (dt, cat, desc, amt))

    conn.commit()

def view_expenses():
    rows = cur.execute("SELECT * FROM expenses;").fetchall()

    print_table(rows)

def show_total_expenses():
    cur.execute("SELECT IFNULL(SUM(amount), 0) FROM expenses")

    (total, ) = cur.fetchone()

    print(f"Total spent: ${float(total):.2f}")

def show_selected_month_expenses():
    selected = input("Enter month (YYYY-MM): ").strip()

    cur.execute("SELECT * FROM expenses WHERE date LIKE ?", (selected + '%',))

    rows = cur.fetchall()
    print_table(rows)


def reset_expenses():
    confirm = input("Are you sure you want to delete all expenses? (y/n): ")

    if confirm == "y" or confirm == "yes":
        cur.execute("DELETE FROM expenses")
        conn.commit()
        print("All expenses wiped clean")
    else:
        print("Reset canceled")


while True:
    print("Menu:")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Show total expenses")
    print("4. Show selected month's expenses")
    print("5. Reset all expenses")
    print("6. Exit")

    choice = int(input("Choose an option (1–6): "))

    if choice == 1:
        add_expense()
    elif choice == 2:
        view_expenses()
    elif choice == 3:
        show_total_expenses()
    elif choice == 4:
        show_selected_month_expenses()
    elif choice == 5:
        reset_expenses()
    elif choice == 6:
        break
    else:
        print("Invalid option. Try again")

print("Goodbye! Thanks for using the Expense Tracker")

conn.close()





# import sqlite3
# from helper import print_table

# conn = sqlite3.connect('expenses.db')
# cur = conn.cursor()

# print("Database connection successful!")

# cur.execute('''
#     CREATE TABLE IF NOT EXISTS expenses (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         date TEXT NOT NULL,
#         category TEXT NOT NULL,
#         description TEXT,
#         amount REAL NOT NULL
#     )
# ''')

# conn.commit()


# # Function to add an expense
# def add_expense():
#     dt = input("Date (YYYY-MM-DD): ")
#     cat = input("Category: ")
#     desc = input("Short description: ")
#     amt = float(input("Amount (in $): "))

#     cur.execute(
#         "INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
#         (dt, cat, desc, amt)
#     )

#     conn.commit()
#     print("Expense added successfully!")


# # # Function to view all expenses
# # def view_expenses():
# #     rows = cur.execute("SELECT * FROM expenses;").fetchall()

# #     for row in rows:
# #         print(row)

# def view_expenses():
#     rows = cur.execute("SELECT * FROM expenses;").fetchall()

#     print_table(rows)

# def show_total_expenses():
#     cur.execute("SELECT IFNULL(SUM(amount), 0) FROM expenses")

#     (total, ) = cur.fetchone()

#     print(f"Total spent: ${float(total):.2f}")

# def show_selected_month_expenses():
#     selected = input("Enter month (YYYY-MM): ").strip()

#     cur.execute("SELECT * FROM expenses WHERE date LIKE ?", (selected + '%',))

#     rows = cur.fetchall()
#     print_table(rows)


# # Main menu loop
# while True:
#     print("\nMenu:")
#     print("1. Add an expense")
#     print("2. View all expenses")
#     print("3. Show total expenses")
#     print("4. Show selected month's expenses")
#     print("5. Reset all expenses")
#     print("6. Exit")

#     choice = int(input("Choose an option (1–6): "))

#     if choice == 1:
#         add_expense()

#     elif choice == 2:
#         view_expenses()

#     elif choice == 3:
#         show_total_expenses()

#     elif choice == 4:
#         print("You chose 4")

#     elif choice == 5:
#         print("You chose 5")

#     elif choice == 6:
#         break

#     else:
#         print("Invalid option. Try again")


# # Task 21: Goodbye message
# print("Goodbye! Thanks for using the Expense Tracker")

# conn.close()





# import sqlite3

# conn = sqlite3.connect('expenses.db')

# cur = conn.cursor()

# print("Database connection successful!")

# cur.execute('''
#     CREATE TABLE IF NOT EXISTS expenses (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         date TEXT NOT NULL,
#         category TEXT NOT NULL,
#         description TEXT,
#         amount REAL NOT NULL
#     )
# ''')

# conn.commit()

# def add_expense():
#     dt = input("Date (YYYY-MM-DD): ")
#     cat = input("Category: ")
#     desc = input("Short description: ")
#     amt = float(input("Amount (in $): "))

#     cur.execute("INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
#                 (dt, cat, desc, amt))

#     conn.commit()

# # add_expense()

# # rows = cur.execute("SELECT * FROM expenses;").fetchall()

# # print(rows)

# def view_expenses():

#     rows = cur.execute("SELECT * FROM expenses;").fetchall()

#     print(rows)

# # view_expenses()

# print("Menu:")
# print("1. Add an expense")
# print("2. View all expenses")
# print("3. Show total expenses")
# print("4. Show selected month's expenses")
# print("5. Reset all expenses")
# print("6. Exit")

# choice = int(input("Choose an option (1–6): "))

# if choice == 1:
#     add_expense()
# elif choice == 2:
#     view_expenses()
# elif choice == 3:
#     print("You chose 3")
# elif choice == 4:
#     print("You chose 4")
# elif choice == 5:
#     print("You chose 5")
# elif choice == 6:
#     print("You chose 6")
# else:
#     print("Invalid option. Try again")

    
# conn.close()








# import sqlite3


# conn = sqlite3.connect('expenses.db')

# cur = conn.cursor()

# print("Database connection successful!")

# # cur.execute('''
# #     CREATE TABLE expenses (
# #         id INTEGER PRIMARY KEY AUTOINCREMENT,
# #         date TEXT NOT NULL,
# #         category TEXT NOT NULL,
# #         description TEXT,
# #         amount REAL NOT NULL
# #     )
# # ''')

# cur.execute('''
#     CREATE TABLE IF NOT EXISTS expenses (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         date TEXT NOT NULL,
#         category TEXT NOT NULL,
#         description TEXT,
#         amount REAL NOT NULL
#     )
# ''')

# conn.commit()


# cur.execute("INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
#             ("2025-08-13", "food", "Lunch", 12.5))

# conn.commit()

# # dt = input("Date (YYYY-MM-DD): ")
# # cat = input("Category: ")
# # desc = input("Short description: ")
# # amt = float(input("Amount (in $): "))

# # dt = input("Date (YYYY-MM-DD): ")
# # cat = input("Category: ")
# # desc = input("Short description: ")
# # amt = float(input("Amount (in $): "))

# # cur.execute("INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
# #             (dt, cat, desc, amt))

# # conn.commit()



# rows = cur.execute("SELECT * FROM expenses;").fetchall()

# print(rows)

# # cur.execute('''PRAGMA table_info(expenses)''')

# # print(cur.fetchall())

# # cur.execute('''PRAGMA table_info(expenses)''')

# # print(cur.fetchall())


# conn.close()





