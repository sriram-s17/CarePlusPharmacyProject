import csv

raw_total = 0
python_total = 0
seen_ids = set()

with open("data/bills.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        amount = int(row["amount"])
        bill_id = row["bill_id"]
        
        raw_total += amount
        
        if bill_id not in seen_ids:
            seen_ids.add(bill_id)
            python_total += amount

print(f"Raw total {raw_total} | PYTHON TOTAL {python_total}")
def mask_phone(phone):
    phone_str = str(phone).zfill(10)
    return "XXXXXX" + phone_str[-4:]

print(mask_phone("0000557549"))

# todo12
import sqlite3
import pandas as pd

# 1. Connect to careplus_raw.db and enable foreign keys
conn_raw = sqlite3.connect("careplus_raw.db")
conn_raw.execute("PRAGMA foreign_keys = ON;")

# 2. Create the four raw tables with the required constraints
conn_raw.executescript("""
CREATE TABLE medicines (
    medicine_id TEXT PRIMARY KEY,
    medicine_name TEXT NOT NULL CHECK(length(trim(medicine_name)) > 0),
    category TEXT NOT NULL,
    unit_price INTEGER NOT NULL CHECK(unit_price > 0)
);

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT NOT NULL CHECK(length(trim(name)) > 0),
    phone TEXT,
    age REAL,
    area TEXT,
    is_member TEXT
);

CREATE TABLE bills (
    bill_id INTEGER,
    bill_date TEXT NOT NULL CHECK(length(trim(bill_date)) > 0),
    customer_id TEXT NOT NULL,
    medicine_id TEXT NOT NULL,
    quantity INTEGER,
    unit_price INTEGER,
    amount INTEGER NOT NULL CHECK(amount > 0),
    payment_mode TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (medicine_id) REFERENCES medicines(medicine_id)
);

CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY,
    customer_id TEXT NOT NULL,
    rating INTEGER,
    review_text TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
""")

# 3. Read CSVs (keeping phone as text so leading zeros survive) and append to tables
medicines_df = pd.read_csv("data/medicines.csv")
customers_df = pd.read_csv("data/customers.csv", dtype={"phone": str})
bills_df = pd.read_csv("data/bills.csv")
reviews_df = pd.read_csv("data/reviews.csv")

medicines_df.to_sql("medicines", conn_raw, if_exists="append", index=False)
customers_df.to_sql("customers", conn_raw, if_exists="append", index=False)
bills_df.to_sql("bills", conn_raw, if_exists="append", index=False)
reviews_df.to_sql("reviews", conn_raw, if_exists="append", index=False)

# 4. Verify row counts
for table in ["medicines", "customers", "bills", "reviews"]:
    count = conn_raw.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {count} rows")

conn_raw.close()


# todo15
import sqlite3
import pandas as pd

conn_raw = sqlite3.connect("careplus_raw.db")

# 1. First query: total bills, total revenue, and average bill
totals_df = pd.read_sql_query("""
    SELECT 
        COUNT(*) AS bills,
        SUM(amount) AS revenue,
        ROUND(AVG(amount), 2) AS average
    FROM bills;
""", conn_raw)
print(totals_df)

# 2. Second query: count bills by payment_mode (reveals 9 messy spellings)
payment_df = pd.read_sql_query("""
    SELECT 
        payment_mode,
        COUNT(*) AS bills
    FROM bills
    GROUP BY payment_mode
    ORDER BY bills DESC;
""", conn_raw)
print("\nPayment mode variants found:", len(payment_df))
print(payment_df)

conn_raw.close()