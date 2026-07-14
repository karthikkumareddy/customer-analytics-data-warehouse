import sqlite3
connection = sqlite3.connect("customer_warehouse.db")
cursor = connection.cursor()
cursor.execute("select * from dim_customer")
result = cursor.fetchall()
for row in result:
    print(row)
cursor.execute("""
SELECT
    c.customer_id,
    c.name,
    c.city,
    o.order_id,
    o.amount
FROM dim_customer c
INNER JOIN fact_orders o
ON c.customer_id = o.customer_id
""")

result = cursor.fetchall()

for row in result:
    print(row) 
cursor.execute("select c.name, SUM(o.amount) AS Total_amount  from dim_customer c INNER JOIN fact_orders o ON o.customer_id = c.customer_id GROUP BY c.name")
result = cursor.fetchall()
for row in result:
    print(row)

cursor.execute("select c.name,MAX(o.amount) AS Highest_amount from dim_customer c inner join fact_orders o ON o.customer_id = c.customer_id GROUP BY c.name ORDER BY Highest_amount DESC") 
result = cursor.fetchone()
print(result)

cursor.execute("SELECT c.name,COUNT(o.order_id) AS Number_of_orders from dim_customer c INNER JOIN fact_orders o ON o.customer_id = c.customer_id GROUP BY c.name,c.customer_id")
result = cursor.fetchall()
for i in result:
    print(i)

cursor.execute("select c.name,SUM(o.amount) AS total_amount from dim_customer c INNER JOIN fact_orders o ON c.customer_id = o.customer_id GROUP BY c.name,c.customer_id")
result = cursor.fetchall()
for i in result:
    print(i)

cursor.execute("select c.city,SUM(o.amount) AS City_wise_Total_Sales FROM dim_customer c INNER JOIN fact_orders o ON c.customer_id = o.customer_id GROUP BY c.city")
result = cursor.fetchall()
for row in result:
    print(row)
    
cursor.execute("select c.name,AVG(o.amount) AS average_amount from dim_customer c inner join fact_orders o ON c.customer_id = o.customer_id GROUP BY c.name")
result = cursor.fetchall()
for row in result:
    print(row)