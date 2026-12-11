import csv
import sqlite3

# Assumptions:
# - users.csv is kept in the same folder with columns: name,email
# - Inserting everything into users_info.db

conn = sqlite3.connect("users_info.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS users")
cur.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

f = open("users.csv", "r", encoding="utf-8")
csv_reader = csv.DictReader(f)

for r in csv_reader:
    user_name = r["name"].strip()
    user_email = r["email"].strip()
    cur.execute("INSERT INTO users (name, email) VALUES (?, ?)", (user_name, user_email))

f.close()
conn.commit()

cur.execute("SELECT * FROM users")
print("Users table contents:")
for record in cur.fetchall():
    print(record)

conn.close()