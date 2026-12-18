import random
import sqlite3

connection = sqlite3.connect("sales.db")
cursor = connection.cursor()

# Remove old tables so the script can run again
cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS products")
cursor.execute("DROP TABLE IF EXISTS customers")

# Create tables
cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    price REAL NOT NULL CHECK (price > 0)
)
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    order_month INTEGER NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# Insert sample data
customers = [
    (1, "Rahul", "Pune"), (2, "Priya", "Mumbai"), (3, "Aman", "Delhi"),
    (4, "Sneha", "Pune"), (5, "Arjun", "Bengaluru"), (6, "Neha", "Mumbai"),
    (7, "Karan", "Delhi"), (8, "Isha", "Bengaluru"),
]

products = [
    (1, "Laptop", "Electronics", 55000), (2, "Smartphone", "Electronics", 18000),
    (3, "Headphones", "Electronics", 2500), (4, "Backpack", "Accessories", 1500),
    (5, "Water Bottle", "Accessories", 400), (6, "Notebook Pack", "Stationery", 250),
    (7, "Desk Lamp", "Home", 900), (8, "Pen Set", "Stationery", 150),
]

random.seed(7)
orders = []
for i in range(1, 51):
    orders.append((i, random.randint(1, 8), random.randint(1, 7), random.randint(1, 4), random.randint(1, 12)))

cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers)
cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products)
cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders)
connection.commit()

# Check that a wrong quantity is rejected and nothing is saved
try:
    cursor.execute("INSERT INTO orders VALUES (900, 1, 1, -5, 12)")
    connection.commit()
except sqlite3.IntegrityError as error:
    connection.rollback()
    print("Insert rejected:", error)


def show(title, query):
    # Run a query and print the result
    print("\n" + title)
    cursor.execute(query)
    for row in cursor.fetchall():
        print(row)


# 1. Revenue by category (JOIN + GROUP BY)
show("Revenue by category:", """
    SELECT p.category, SUM(o.quantity * p.price) AS revenue
    FROM orders o
    JOIN products p ON o.product_id = p.product_id
    GROUP BY p.category
    ORDER BY revenue DESC
""")

# 2. Customers who spent more than the average customer (HAVING + subquery)
show("Customers above average spending:", """
    SELECT c.name, SUM(o.quantity * p.price) AS total_spent
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN products p ON o.product_id = p.product_id
    GROUP BY c.customer_id
    HAVING total_spent > (
        SELECT AVG(total) FROM (
            SELECT SUM(o2.quantity * p2.price) AS total
            FROM orders o2
            JOIN products p2 ON o2.product_id = p2.product_id
            GROUP BY o2.customer_id
        )
    )
    ORDER BY total_spent DESC
""")

# 3. Top product in each city (CTE + RANK)
show("Top product in each city:", """
    WITH city_sales AS (
        SELECT c.city, p.name AS product, SUM(o.quantity * p.price) AS revenue
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN products p ON o.product_id = p.product_id
        GROUP BY c.city, p.name
    ),
    ranked AS (
        SELECT city, product, revenue,
               RANK() OVER (PARTITION BY city ORDER BY revenue DESC) AS rank_no
        FROM city_sales
    )
    SELECT city, product, revenue FROM ranked WHERE rank_no = 1
""")

# 4. Monthly revenue with running total (window function)
show("Monthly revenue with running total:", """
    WITH monthly AS (
        SELECT o.order_month AS month, SUM(o.quantity * p.price) AS revenue
        FROM orders o
        JOIN products p ON o.product_id = p.product_id
        GROUP BY o.order_month
    )
    SELECT month, revenue, SUM(revenue) OVER (ORDER BY month) AS running_total
    FROM monthly
    ORDER BY month
""")

# 5. Products that were never ordered (LEFT JOIN)
show("Products never ordered:", """
    SELECT p.name, p.category
    FROM products p
    LEFT JOIN orders o ON p.product_id = o.product_id
    WHERE o.order_id IS NULL
""")

connection.close()
