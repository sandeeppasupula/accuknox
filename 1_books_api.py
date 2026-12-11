import sqlite3
import requests

# Assumptions:
# - Pulling sample book data from Open Library API just so we have real JSON to work with.
# - Saving title, first author, and first publish year into a local sqlite file.

resp = requests.get("https://openlibrary.org/search.json?q=python&limit=5")
res_json = resp.json()

db = sqlite3.connect("books_data.db")
c = db.cursor()

c.execute("DROP TABLE IF EXISTS books")
c.execute("""
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

books_list = res_json.get("docs", [])
for item in books_list:
    b_title = item.get("title", "Unknown")
    auth_list = item.get("author_name")
    if auth_list and len(auth_list) > 0:
        b_author = auth_list[0]
    else:
        b_author = "Unknown"
    b_year = item.get("first_publish_year")

    c.execute(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (b_title, b_author, b_year)
    )

db.commit()

c.execute("SELECT * FROM books")
all_books = c.fetchall()
print("Saved books:")
for row in all_books:
    print(row)

db.close()