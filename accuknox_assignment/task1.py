import requests
import sqlite3


URL = "https://openlibrary.org/search.json"
params = {
    "q": "data analysis",
    "limit": 10,
    "fields": "title,author_name,first_publish_year",
}

response = requests.get(URL, params=params, timeout=15)
response.raise_for_status()          
books = response.json()["docs"]

conn = sqlite3.connect("books.db")
cur = conn.cursor()
cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER,
        UNIQUE(title, author)
    )
""")

for book in books:
    title = book.get("title", "Unknown")
    author = book.get("author_name", ["Unknown"])[0]   
    year = book.get("first_publish_year")
    cur.execute(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year),
    )

conn.commit()

print("Books saved in database:")
for row in cur.execute("SELECT title, author, year FROM books"):
    print(row)

conn.close()