import mysql.connector
import pandas as pd

# 1️⃣ Load CLEANED data
df = pd.read_csv("data/cafe_sales_cleaned.csv")

# 2️⃣ Convert NaN → None (CRITICAL)
df = df.where(pd.notnull(df), None)

# 3️⃣ Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",        # or python_user
    password="may29",
    database="cafe_analytics"
)

cursor = conn.cursor()

# 4️⃣ Insert query
insert_query = """
INSERT INTO cafe_sales_cleaned
(transaction_id, item, quantity, price_per_unit, total_spent,
 payment_method, location, transaction_date)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

# 5️⃣ Insert rows
for _, row in df.iterrows():
    cursor.execute(insert_query, tuple(row))

conn.commit()
cursor.close()
conn.close()

print("✅ Cleaned data loaded into MySQL successfully")