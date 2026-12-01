#doto 8
def calculate_bill(unit_price, quantity, is_member=False):

    total = unit_price * quantity

    if is_member:
        total = total * 0.90

    return round(total)


member_bill = calculate_bill(150, 2, True)

guest_bill = calculate_bill(150, 2)

print("Member Bill:", member_bill)
print("Guest Bill:", guest_bill)

#todo 11
def mask_phone(phone):
    hidden = "XXXXXX" + phone[-4:]
    return hidden

phone = "0000557549"

result = mask_phone(phone)

print(result)

#todo 12

import pandas as pd
import sqlite3

# 1. Database name
raw_db = "careplus_raw.db"

# 2. Connect to database
conn = sqlite3.connect(raw_db)

# Enable foreign key rules
conn.execute("PRAGMA foreign_keys = ON")

# 3. Remove old tables if they exist (fresh setup)
conn.executescript("""
DROP TABLE IF EXISTS bills;
DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS medicines;
""")

# 4. Create medicines table
conn.execute("""
CREATE TABLE medicines (
    medicine_id TEXT PRIMARY KEY,
    medicine_name TEXT NOT NULL CHECK(TRIM(medicine_name) <> ''),
    category TEXT,
    unit_price REAL CHECK(unit_price > 0)
)
""")

# 5. Create customers table
conn.execute("""
CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT NOT NULL CHECK(TRIM(name) <> ''),
    phone TEXT,
    age INTEGER,
    area TEXT,
    is_member TEXT
)
""")

# 6. Create bills table
conn.execute("""
CREATE TABLE bills (
    bill_id TEXT,
    bill_date TEXT NOT NULL CHECK(TRIM(bill_date) <> ''),
    customer_id TEXT,
    medicine_id TEXT,
    quantity INTEGER,
    unit_price REAL,
    amount REAL CHECK(amount > 0),
    payment_mode TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (medicine_id) REFERENCES medicines(medicine_id)
)
""")

# 7. Create reviews table
conn.execute("""
CREATE TABLE reviews (
    review_id TEXT PRIMARY KEY,
    customer_id TEXT,
    rating INTEGER,
    review_text TEXT
)
""")

# 8. Read medicines CSV
medicines_df = pd.read_csv(
    "data/medicines.csv",
    dtype={"medicine_id": str}
)

# 9. Read customers CSV (phone as text)
customers_df = pd.read_csv(
    "data/customers.csv",
    dtype={
        "customer_id": str,
        "phone": str
    }
)

# 10. Read bills CSV
bills_df = pd.read_csv(
    "data/bills.csv",
    dtype={
        "bill_id": str,
        "customer_id": str,
        "medicine_id": str
    }
)

# 11. Read reviews CSV
reviews_df = pd.read_csv(
    "data/reviews.csv",
    dtype={
        "review_id": str,
        "customer_id": str
    }
)

# 12. Insert medicines data
medicines_df.to_sql(
    "medicines",
    conn,
    if_exists="append",
    index=False
)

# 13. Insert customers data
customers_df.to_sql(
    "customers",
    conn,
    if_exists="append",
    index=False
)

# 14. Insert bills data
bills_df.to_sql(
    "bills",
    conn,
    if_exists="append",
    index=False
)

# 15. Insert reviews data
reviews_df.to_sql(
    "reviews",
    conn,
    if_exists="append",
    index=False
)

# 16. Check record counts
print("Medicines:", pd.read_sql(
    "SELECT COUNT(*) FROM medicines", conn
).iloc[0, 0])

print("Customers:", pd.read_sql(
    "SELECT COUNT(*) FROM customers", conn
).iloc[0, 0])

print("Bills:", pd.read_sql(
    "SELECT COUNT(*) FROM bills", conn
).iloc[0, 0])

print("Reviews:", pd.read_sql(
    "SELECT COUNT(*) FROM reviews", conn
).iloc[0, 0])

# 17. Close connection
conn.close()

print("Database created and data loaded successfully!")


#tODO 13
import pandas as pd
import sqlite3

# Database name
raw_db = "careplus_raw.db"

# Create function
import pandas as pd
import sqlite3

raw_db = "careplus_raw.db"

def q(title, sql, db=raw_db):

    conn = sqlite3.connect(db)

    result = pd.read_sql(sql, conn)

    print("\n" + title)

    print(result.head(10).to_string(index=False))

    conn.close()

    return result
customers = q(
    "Customer Details",
    "SELECT * FROM customers"
)
medicines = q(
    "Medicine Details",
    "SELECT * FROM medicines"
)