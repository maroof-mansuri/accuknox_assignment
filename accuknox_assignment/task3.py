
import csv
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("users.db")

cursor = connection.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")

# Read CSV file
with open("users.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
            INSERT OR IGNORE INTO users (name, email)
            VALUES (?, ?)
        """, (row["name"], row["email"]))

# Save changes
connection.commit()

# Display inserted users
cursor.execute("SELECT * FROM users")

users = cursor.fetchall()

print("Users stored in database:")

for user in users:
    print(user)

# Close connection
connection.close()

print("\nCSV data imported successfully!")
