import sqlite3

conn = sqlite3.connect("sql_runner.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS Customers (customer_id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT, age INTEGER, country TEXT)")
cur.execute("INSERT INTO Customers (first_name, last_name, age, country) VALUES ('John', 'Doe', 30, 'USA'), ('Robert', 'Luna', 22, 'USA'), ('David', 'Robinson', 25, 'UK'), ('Betty', 'Doe', 28, 'UAE')")

conn.commit()
conn.close()
print("✅ Database initialized successfully!")
