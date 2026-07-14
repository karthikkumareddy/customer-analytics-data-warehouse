import sqlite3
connection = sqlite3.connect("customer_warehouse.db")
cursor = connection.cursor()
cursor.execute("""
  CREATE table IF NOT EXISTS dim_customer(
               customer_id INT PRIMARY KEY,
               name TEXT,
               city TEXT);
               """)
cursor.execute("""
CREATE TABLE IF NOT EXISTS fact_orders(
              order_id INT PRIMARY KEY,
              customer_id INT,
              amount REAL,
              FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id)
              );
              """)
import os

print("Current Folder:", os.getcwd())

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())
connection.commit()
connection.close()