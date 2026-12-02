"""CarePlus Pharmacy - Group Project (code skeleton)
Run from the folder that contains data/:   python3 careplus_project.py
Packages: pandas, matplotlib, scikit-learn   (csv and sqlite3 come with Python)

Business goal : clean the pharmacy's billing data, answer the owner's 5 questions and give 3 decisions.
Method        : DETECT in SQL -> FIX in pandas -> VERIFY in SQL.
Final check   : Python total = SQL total = pandas total = Rs 83,825   (the owner's notebook shows Rs 85,345)

Write your code under each TODO. Everything else in this file is a comment.
CarePlus_Agenda.txt is your day-by-day brief: what each day is about and the names to use.
"""


# TODO 1: Imports
#   standard library : csv, os, sqlite3
#   data             : pandas (as pd)
#   charts           : matplotlib with the "Agg" backend, matplotlib.pyplot (as plt)
#   machine learning : KMeans, LinearRegression, DecisionTreeClassifier, RandomForestClassifier, StandardScaler,
#                      train_test_split, accuracy_score, confusion_matrix, mean_absolute_error, r2_score

# Standard library
import csv
import os
import sqlite3

# Data manipulation
import pandas as pd

# Data visualization
import matplotlib
matplotlib.use("Agg") # Save charts as image files instead of opening windows
import matplotlib.pyplot as plt 


# Machine learning - Models
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Machine learning - Preprocessing
from sklearn.preprocessing import StandardScaler

# Machine learning - Data splitting
from sklearn.model_selection import train_test_split

# Machine learning - Evaluation metrics
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    accuracy_score,
    confusion_matrix
)

# TODO 2: Setup - make the program run from the folder of this file, create the folders clean, charts and output,
#         and delete old careplus_raw.db / careplus.db files so every run starts fresh.

# Get the directory where this Python script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Change the current working directory to the script's directory
os.chdir(BASE_DIR)

# Create required folders if they don't already exist
folders = ["clean", "charts", "output"]

for folder in folders:
    if not os.path.exists(folder):
        os.makedirs(folder)

# Remove old database files to start fresh
database_files = ["careplus.db", "careplus_raw.db"]

for db_file in database_files:
    if os.path.exists(db_file):
        os.remove(db_file)

# ======================================================================
# DAY 1 - IT Foundation + Python
# ======================================================================



# %%
# ---- d1_files (IT Foundation) ----
# Owner's 5 questions: 1) How much did we earn? 2) Which category earns the most? 3) When are we busiest?
#                      4) Who are our best customers? 5) What do customers complain about?
# TODO 3: Print the sorted list of files in the data folder.
# In class (by hand): copy data/ to a backup folder and make it read-only; open bills.csv in Excel:
# sort, filter, SUM(amount), pivot payment_mode. Look for the 4 problems by eye.

files = sorted(os.listdir("data"))
print(files)


# %%
# ---- d1_basics (Python) ----
# TODO 4: Declare venue (str), unit_price (int), quantity (int), is_member (bool), name (str) and subtotal = unit_price x quantity.
#         Values: CarePlus, 150, 2, True, Arjun (Vitamin C Tablets, 2 packs). Print one sentence with an f-string.

venue = "CarePlus"
unit_price = 150
quantity = 2
is_member = True
name = "Arjun"
subtotal = unit_price * quantity

print(f"{name} bought {quantity} packs of Vitamin C Tablets at {venue}. Total bill: ₹{subtotal}")


# %%
# ---- d1_decisions (if / for / while) ----
# TODO 5: For the bill totals 150, 360 and 800 print Small bill (< 200), Medium bill (< 500) or Large bill (if / elif / else).
bill_totals = [150, 360, 800]

for amount in bill_totals:
    if amount < 200:
        print("Small bill")
    elif amount < 500:
        print("Medium bill")
    else:
        print("Large bill")


# TODO 6: Declare packs = 40 and weeks = 0. With a while loop (4 packs sold per week) count the weeks until packs reach 6 or fewer.
# Expected: Reorder Vitamin C after 9 weeks

packs = 40
weeks = 0

while packs > 6:
    packs = packs - 4
    weeks = weeks + 1

print("Reorder Vitamin C after", weeks, "weeks")


# %%
# ---- d1_collections (list, tuple, dict, set) ----
# TODO 7: Declare cart (list of (medicine, unit_price, quantity) tuples), prices (dict) and categories (set) for
#         Pain Relief Tablets: 45 x 2 packs and Vitamin C Tablets: 150 x 1 pack (categories: Pain and Fever, Vitamins, Pain and Fever).
#         Declare expensive (list comprehension: medicines priced above 100 a pack). Print the results.

cart = [
    ("Pain Relief Tablets", 45, 2),
    ("Vitamin C Tablets", 150, 1)
]

# Dictionary
prices = {
    "Pain Relief Tablets": 45,
    "Vitamin C Tablets": 150
}

# Set
categories = {
    "Pain and Fever",
    "Vitamins",
    "Pain and Fever"
}

# List comprehension
expensive = [medicine for medicine, price in prices.items() if price > 100]

# Print results
print("Cart:", cart)
print("Prices:", prices)
print("Categories:", categories)
print("Expensive Medicines:", expensive)

# %%
# ---- d1_function ----
# TODO 8: Write the function calculate_bill(unit_price, quantity, is_member=False).
#         It returns the bill total. CarePlus Card members get 10% off, rounded to a whole rupee.
# Expected: member bill 270 | guest bill 300
def calculate_bill(unit_price, quantity, is_member=False):

    total = unit_price * quantity

    if is_member:
        total = total * 0.90

    return round(total)


member_bill = calculate_bill(150, 2, True)

guest_bill = calculate_bill(150, 2)

print("Member Bill:", member_bill)
print("Guest Bill:", guest_bill)


# %%
# ---- d1_csv (files, try/except) : the FIRST of the three totals ----
# TODO 9: Open data/bills_2024.csv (it does not exist) inside try / except so the program does not crash.

try:
    with open("Data/bills_2024.csv", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found!")


# TODO 10: Read data/bills.csv with csv.DictReader. Declare raw_total (all rows) and python_total (each bill_id counted once).
# Expected: Raw total 85345 | PYTHON TOTAL 83825

raw_total = 0
python_total = 0
seen_ids = set()

with open("data/bills.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        amount = float(row["amount"])
        bill_id = row["bill_id"]
        
        raw_total += amount
        
        if bill_id not in seen_ids:
            seen_ids.add(bill_id)
            python_total += amount

print(f"Raw total {raw_total} | PYTHON TOTAL {python_total}")

# ======================================================================
# DAY 2
# ======================================================================

# TODO 11:
def mask_phone_number(phoneno):
    return "XXXXXX"+ phoneno.strip()[-4:]

print("Masked number:", mask_phone_number("0000557549"))


# TODO 12:
raw_db = "careplus_raw.db"
connection = sqlite3.connect(raw_db)

connection.execute("""CREATE TABLE medicines IF NOT EXISTS (
    medicine_id INT PRIMARY KEY,
    medicine_name VARCHAR(100) NOT NULL,
    category VARCHAR(100),
    unit_price DECIMAL(20, 2) CHECK unit_price > 0
);
CREATE TABLE customers IF NOT EXISTS (
    customer_id PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    age,
    area,
    is_member
);
""")

# Connect to careplus_raw.db and enable foreign keys
conn_raw = sqlite3.connect("careplus_raw.db")
conn_raw.execute("PRAGMA foreign_keys = ON;")

# Create the four raw tables with the required constraints
conn_raw.executescript("""
CREATE TABLE medicines (
    medicine_id VARCHAR(10) PRIMARY KEY,
    medicine_name VARCHAR(100) NOT NULL CHECK(length(trim(medicine_name)) > 0),
    category VARCHAR(100) NOT NULL,
    unit_price INT NOT NULL CHECK(unit_price > 0)
);

CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL CHECK(length(trim(name)) > 0),
    phone VARCHAR(12),
    age INT,
    area VARCHAR(100),
    is_member VARCHAR(10)
);

CREATE TABLE bills (
    bill_id INT,
    bill_date DATE NOT NULL CHECK(length(trim(bill_date)) > 0),
    customer_id VARCHAR(10) NOT NULL,
    medicine_id VARCHAR(10) NOT NULL,
    quantity INT,
    unit_price DECIMAL(20,2),
    amount INT NOT NULL CHECK(amount > 0),
    payment_mode VARCHAR(20),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (medicine_id) REFERENCES medicines(medicine_id)
);

CREATE TABLE reviews (
    review_id INT PRIMARY KEY,
    customer_id VARCHAR(10) NOT NULL,
    rating INT,
    review_text TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
""")

# Read CSVs (keeping phone as text so leading zeros survive) and append to tables
medicines_df = pd.read_csv("data/medicines.csv")
customers_df = pd.read_csv("data/customers.csv", dtype={"phone": str})
bills_df = pd.read_csv("data/bills.csv")
reviews_df = pd.read_csv("data/reviews.csv")

medicines_df.to_sql("medicines", conn_raw, if_exists="append", index=False)
customers_df.to_sql("customers", conn_raw, if_exists="append", index=False)
bills_df.to_sql("bills", conn_raw, if_exists="append", index=False)
reviews_df.to_sql("reviews", conn_raw, if_exists="append", index=False)

# Verify row counts
for table in ["medicines", "customers", "bills", "reviews"]:
    count = conn_raw.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {count} rows")

# TODO 13:

def q(title, sql, db=conn_raw):
    result = pd.read_sql(sql, db)
    print("\n" + title)
    print(result.head(10).to_string(index=False))
    return result

customers = q("Customer Details", "SELECT * FROM customers")
medicines = q("Medicine Details", "SELECT * FROM medicines")


# TODO 14:
suspicious_bills = q("Suspicious quantity bills:", """
SELECT bill_id, bill_date, quantity, amount
FROM bills
WHERE quantity > 5
ORDER BY quantity DESC
LIMIT 5;
""", conn_raw)


# TODO 15:
totals_df = q("Summary of bills:","""
    SELECT 
        COUNT(*) AS bills,
        SUM(amount) AS revenue,
        ROUND(AVG(amount), 2) AS average
    FROM bills;
""")

payment_df = q("Bills count by payment_mode","""
    SELECT 
        payment_mode,
        COUNT(*) AS bills
    FROM bills
    GROUP BY payment_mode
    ORDER BY bills DESC;
""")

# TODO 16:
category_df = q(
    "Category-wise revenue",
    """
    SELECT
        m.category,
        SUM(b.amount) AS revenue
    FROM bills b
    JOIN medicines m
        ON b.medicine_id = m.medicine_id
    GROUP BY m.category
    ORDER BY revenue DESC
    """
)

conn_raw.close()