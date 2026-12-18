import random
import matplotlib.pyplot as plt

# Sample sales data: (product, category, price)
products = [
    ("Laptop", "Electronics", 55000),
    ("Smartphone", "Electronics", 18000),
    ("Headphones", "Electronics", 2500),
    ("Backpack", "Accessories", 1500),
    ("Water Bottle", "Accessories", 400),
    ("Notebook Pack", "Stationery", 250),
    ("Desk Lamp", "Home", 900),
]

customers = ["Rahul", "Priya", "Aman", "Sneha", "Arjun", "Neha", "Karan", "Isha"]

random.seed(7)

# Create 60 random orders
orders = []
for i in range(1, 61):
    product = random.choice(products)
    order = {
        "order_id": i,
        "customer": random.choice(customers),
        "product": product[0],
        "category": product[1],
        "quantity": random.randint(1, 4),
        "price": product[2],
        "month": random.randint(1, 12),
    }
    order["revenue"] = order["quantity"] * order["price"]
    orders.append(order)


def total_by(key):
    # Add up revenue for each value of the given key (category, customer, month)
    totals = {}
    for order in orders:
        name = order[key]
        if name in totals:
            totals[name] += order["revenue"]
        else:
            totals[name] = order["revenue"]
    return totals


def moving_average(values, window=3):
    # Average of the current value and the previous values
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        part = values[start:i + 1]
        result.append(sum(part) / len(part))
    return result


# Overall numbers
total_revenue = sum(order["revenue"] for order in orders)
average_order = total_revenue / len(orders)

print("Total revenue:", total_revenue)
print("Average order value:", round(average_order, 2))

# Revenue by category
print("\nRevenue by category:")
category_totals = total_by("category")
for category, amount in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
    print(category, ":", amount)

# Top 3 customers
print("\nTop 3 customers:")
customer_totals = total_by("customer")
top_customers = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:3]
for customer, amount in top_customers:
    print(customer, ":", amount)

# Find unusually large orders (more than 2 standard deviations above the average)
variance = sum((order["revenue"] - average_order) ** 2 for order in orders) / len(orders)
std_dev = variance ** 0.5

print("\nUnusually large orders:")
for order in orders:
    if order["revenue"] > average_order + 2 * std_dev:
        print("Order", order["order_id"], ":", order["product"], "x", order["quantity"], "=", order["revenue"])

# Monthly revenue and moving average
month_totals = total_by("month")
months = sorted(month_totals)
monthly_revenue = [month_totals[m] for m in months]
average_line = moving_average(monthly_revenue)

# Bar chart with moving average line
plt.bar(months, monthly_revenue, label="Monthly revenue")
plt.plot(months, average_line, color="red", marker="o", label="3 month moving average")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Sales Revenue")
plt.legend()
plt.tight_layout()

plt.savefig("monthly_revenue.png")
plt.show()
