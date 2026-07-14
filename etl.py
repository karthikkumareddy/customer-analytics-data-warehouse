import pandas as pd
import sqlite3
customers = pd.read_csv("customer.csv")
orders = pd.read_csv("order.csv")
customers = customers.drop_duplicates()
customers = customers.dropna(subset=["City"])
connection = sqlite3.connect("customer_warehouse.db")
cursor = connection.cursor()
for index, row in customers.iterrows():
    cursor.execute("""
        INSERT OR IGNORE INTO dim_customer
        (customer_id, name, city)
        VALUES (?, ?, ?)
    """,
    (
        int(row["Customer_id"]),
        row["Name"],
        row["City"]
    ))
    for index, row in orders.iterrows():
        cursor.execute("""
        INSERT OR IGNORE INTO fact_orders
        (order_id, customer_id, amount)
        VALUES (?, ?, ?)
    """,
    (
        int(row["order_id"]),
        int(row["customer_id"]),
        int(row["amount"])
    ))
    connection.commit()
    cursor.execute("SELECT * FROM dim_customer")
print(cursor.fetchall())
cursor.execute("SELECT * FROM fact_orders")
print(cursor.fetchall())
connection.close()