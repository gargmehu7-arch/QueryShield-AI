import sqlite3

conn = sqlite3.connect("company_ops.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_city TEXT,
    product_category TEXT,
    amount REAL,
    status TEXT,
    order_date TEXT
)
""")

sample_data = [
    (101, 'Mumbai', 'Electronics', 45000, 'Delivered', '2026-11-01'),
    (102, 'Delhi', 'Fashion', 3200, 'Returned', '2026-11-03'),
    (103, 'Bangalore', 'Electronics', 62000, 'Delivered', '2026-11-05'),
    (104, 'Delhi', 'Electronics', 28000, 'Returned', '2026-11-07'),
    (105, 'Greater Noida', 'Home', 5400, 'Delivered', '2026-11-10'),
    (106, 'Mumbai', 'Fashion', 4100, 'Returned', '2026-11-12')
]

cursor.executemany("INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?, ?, ?)", sample_data)
conn.commit()
conn.close()
print("Database 'company_ops.db' successfully created!")
