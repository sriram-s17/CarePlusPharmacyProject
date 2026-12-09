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
import sqlite3 # version 3

# Data manipulation
import pandas as pd

# Data visualization
import matplotlib
matplotlib.use("Agg") # Save charts as image files instead of opening windows # Anti Grain Geometry
import matplotlib.pyplot as plt 


# Machine learning - Models
from sklearn.cluster import KMeans # group customers
from sklearn.linear_model import LinearRegression # predict bill amount
from sklearn.tree import DecisionTreeClassifier # predict digital pay or cash
from sklearn.ensemble import RandomForestClassifier # predict digital pay or cash (stronger than decision tree)

# Machine learning - Preprocessing
from sklearn.preprocessing import StandardScaler # scaling quantity, price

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
# abspath - C:\Project\CarePlusPharmacyProject\careplus_project.py
# dirname - C:\Project\CarePlusPharmacyProject
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Change the current working directory to the script's directory
os.chdir(BASE_DIR)

# Create required folders if they don't already exist
folders = ["clean", "charts", "output"]

for folder in folders:
    if not os.path.exists(folder):
        os.makedirs(folder) # create folder

# Remove old database files to start fresh
database_files = ["careplus.db", "careplus_raw.db"]

for db_file in database_files:
    if os.path.exists(db_file):
        os.remove(db_file) # delete file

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

# listdir = ['backup', 'medicines.csv', 'customers.csv', 'bills.csv', 'reviews.csv']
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
# output: Arjun bought 2 packs of Vitamin C Tablets at CarePlus. Total bill: ₹300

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
# cart[0] => ("Pain Relief Tablets", 45, 2)
# cart[0][1] => 45

# Dictionary
prices = {
    "Pain Relief Tablets": 45,
    "Vitamin C Tablets": 150
}
# prices["Pain Relief Tablets"]  # 45

# Set
categories = {
    "Pain and Fever",
    "Vitamins",
    "Pain and Fever"
}
# categories = {pain and fever, vitamins}  # duplicates removed


# List comprehension
expensive = [medicine for medicine, price in prices.items() if price > 100]
# expensive => ['Vitamin C Tablets']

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
    # dictreader = [{"bill_id": "1", "amount": "100"}, {"bill_id": "2", "amount": "200"}]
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
conn_raw = sqlite3.connect("careplus_raw.db")
conn_raw.execute("PRAGMA foreign_keys = ON;")

# Create the four raw tables with the required constraints
conn_raw.executescript("""
CREATE TABLE medicines (
    medicine_id VARCHAR(10) PRIMARY KEY,
    medicine_name VARCHAR(100) NOT NULL CHECK(length(trim(medicine_name)) > 0),
    category VARCHAR(100),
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
    amount DECIMAL(20, 2) NOT NULL CHECK(amount > 0),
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
medicines = pd.read_csv("data/medicines.csv")
customers = pd.read_csv("data/customers.csv", dtype={"phone": str})
bills = pd.read_csv("data/bills.csv")
reviews = pd.read_csv("data/reviews.csv")

medicines.to_sql("medicines", conn_raw, if_exists="append", index=False)
customers.to_sql("customers", conn_raw, if_exists="append", index=False)
bills.to_sql("bills", conn_raw, if_exists="append", index=False)
reviews.to_sql("reviews", conn_raw, if_exists="append", index=False)

# Verify row counts
for table in ["medicines", "customers", "bills", "reviews"]:
    result = conn_raw.execute(f"SELECT COUNT(*) FROM {table}")
    count = result.fetchone()[0]
    print(f"{table}: {count} rows")


# TODO 13:

def q(title, sql, db=conn_raw):
    result = pd.read_sql(sql, db)
    print("\n" + title)
    print(result.head(10).to_string(index=False))
    return result

# TODO 14:
suspicious_bills = q("Suspicious quantity bills:", """
    SELECT bill_id, bill_date, quantity, amount
    FROM bills
    WHERE quantity > 5
    ORDER BY quantity DESC
    LIMIT 5;
""")

missing_ages_df = q("Customers with Missing Age","""
  SELECT COUNT(*) AS missing_age
  FROM customers
  WHERE age IS NULL
""")

# TODO 15:
bills_summary_df = q("Summary of bills:","""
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

# TODO 17:
repeated_bill_df = q("Repeated Bill IDs",
  """
  SELECT
      bill_id,
      COUNT(*) AS copies
  FROM bills
  GROUP BY bill_id
  HAVING COUNT(*) > 1
  ORDER BY bill_id
  """)

conn_raw.close()


# ======================================================================
# DAY 3
# ======================================================================


# TODO 18:
print("bills shape:", bills.shape)  # Expected: (rows, columns) = (406, 8)
print(bills.head()) # first 5 rows
print(customers.head())
print("\nMissing values in bills:\n", bills.isnull().sum()) # isnull retunrs True or False, # sum returns count True column wise
print("\nMissing values in customers:\n", customers.isnull().sum())  # age: 10
print("\nRepeated bill_ids:", bills["bill_id"].duplicated().sum())  # 6 # duplicated return True for duplicate # sum counts how many True
print("\nRaw payment_mode counts:\n", bills["payment_mode"].value_counts(dropna=False)) # count unique value (ex: GPay: 184, GPAY: 6) # dropna False - count missing values
print("\nSummary stats:\n", bills[["quantity", "unit_price", "amount"]].describe())
#std - common differnce between all values
#percentile - 50% mean 203th value in ascending order of values

# TODO 19: Fix the 4 problems one at a time
customers["phone"] = customers["phone"].apply(mask_phone_number)  # Day 2 helper
# apply() pass each value to mask phone number

# 1. Repeated bills: keep first occurrence
bills_clean = bills.drop_duplicates(subset="bill_id", keep="first")
# subset - search duplicate on which columns

# 2. Payment mode: strip, lowercase, map to canonical values
payment_map = {
    "GPay":"GPay",
    "Card":"Card",
    "Cash":"Cash",
    "cash": "Cash",
    "CARD":"Card",
    "GPAY":"GPay",
    "G-Pay":"GPay",
    "Google Pay": "GPay",
    "gpay": "GPay"
}
bills_clean["payment_mode"] = (bills_clean["payment_mode"].astype(str).str.strip().map(payment_map))
# map - convert values based on given payment map

# 3. Quantity typos: where quantity * unit_price != amount, fix quantity using whole-number division

# filter wrong quantities row and return as True for wrong quantities or False for correct quantities,, that is mask
typo_mask = bills_clean["quantity"] * bills_clean["unit_price"] != bills_clean["amount"]

# loc - normmally select rows and column like using square bracket
# correcting wrong quantities
bills_clean.loc[typo_mask, "quantity"] = (
    bills_clean.loc[typo_mask, "amount"] // bills_clean.loc[typo_mask, "unit_price"]
)

# 4. Missing age: fill with median and cast to int
# median - middle value in asscending order
median_age = customers["age"].median()
customers["age"] = customers["age"].fillna(median_age).astype(int) # astye convert full column to integer column

pandas_total = int(bills_clean["amount"].sum()) # 83825
print(f"\nCleaned bills: {len(bills_clean)} | pandas_total: {pandas_total}")  # 400 and 83825

# TODO 20: Merge bills, medicines and customers into `full` and add new columns
full = (
    bills_clean.merge(
        medicines[["medicine_id", "medicine_name", "category"]],
        on="medicine_id", # merge based on medicine id
        how="left", # all values in bills will come but only matching values in medicines
    )
    .merge(
        customers[["customer_id", "age", "is_member"]],
        on="customer_id",
        how="left", # values in combine bills and medicine will come
    )
)
print("Rows before merge:", len(bills_clean), "| Rows after merge:", len(full))  # 400 and 400

# dt - accessor
full["bill_date"] = pd.to_datetime(full["bill_date"])

# creating new columns
full["month"] = full["bill_date"].dt.month # return 1 to 12
full["weekday"] = full["bill_date"].dt.day_name() 
# converting True or False to 1 or 0 using astype(int)
full["weekend"] = (full["bill_date"].dt.dayofweek >= 5).astype(int) # dayofweek returns 0 to 6 # starting from monday
full["member"] = (full["is_member"] == "Yes").astype(int)
# isin() - return True or False if payment_mode available in Gpay or card
full["digital"] = full["payment_mode"].isin(["GPay", "Card"]).astype(int)

print(full.head().to_string())

# TODO 21: Strict SQLite database `careplus.db`
db_path = "careplus.db"
conn = sqlite3.connect(db_path)

conn.execute("DROP TABLE IF EXISTS bills;")

# creating table with all constraints
# primary key = unique and not null
conn.execute("""
CREATE TABLE bills (
    bill_id INTEGER PRIMARY KEY, 
    bill_date TEXT NOT NULL,
    customer_id INTEGER NOT NULL,
    medicine_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity BETWEEN 1 AND 6),
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    amount REAL NOT NULL CHECK (amount > 0),
    payment_mode TEXT NOT NULL CHECK (payment_mode IN ('GPay', 'Card', 'Cash'))
);
""")

# bills_for_db = bills_clean.copy()
# bills_for_db["bill_date"] = bills_for_db["bill_date"].astype(str)

# to_sql - pandas function, create table and insert value
# if_exists = append values instead of creating new table
# index - false - remove index(0, 1, 2..) column
bills_clean.to_sql("bills", conn, if_exists="append", index=False)

# save the values
conn.commit()

# Optional test: try loading raw `bills` into a spare table to verify CHECK/PK constraints reject dirty rows
try:
    conn.execute("CREATE TEMP TABLE bills_test AS SELECT * FROM bills WHERE 0;")
    raw_copy = bills.copy()
    raw_copy["bill_date"] = raw_copy["bill_date"].astype(str)
    # Note: CREATE TABLE AS SELECT doesn't copy constraints; use a strict temp table if testing constraints
except sqlite3.Error as err:
    print("Refused dirty data:", err)

# TODO 22: Prove with SQL using your `q` helper (passing `db` as 3rd argument)
dup_check = q("Repeated Bill IDs:",
    "SELECT bill_id, COUNT(*) AS cnt FROM bills GROUP BY bill_id HAVING COUNT(*) > 1;",
    conn,
)
pay_check = q("Count payment modes:",
    "SELECT payment_mode, COUNT(*) AS bills FROM bills GROUP BY payment_mode ORDER BY payment_mode;",
    conn,
)
sql_total = q("Total Bills and Revenue:",
    "SELECT COUNT(*) AS bill_count, SUM(amount) AS revenue FROM bills;",
    conn,
)

# TODO 23: Three totals check (`python_total` comes from Day 1)
# Finding sql total
sql_rev = int(sql_total["revenue"].iloc[0])

status = "ALL AGREE" if (python_total == sql_rev == pandas_total) else "MISMATCH"
print(f"THE THREE TOTALS: Python {python_total} | SQL {sql_rev} | pandas {pandas_total}")
print(status)

# TODO 24: Shared palette
BLUE = "#2a78d6" # hexadecimal code
ORANGE = "#eb6834"

# TODO 25: Chart 1 - Revenue by category (smallest to largest so largest is on top)
CHARTS_DIR = "charts\\"
by_category = full.groupby("category")["amount"].sum().sort_values(ascending=True)
plt.figure(figsize=(8, 4.5)) # width, height # unit = inch
by_category.plot(kind="barh", color=BLUE)
plt.title("Revenue by category")
plt.xlabel("Revenue (Rs)")
plt.ylabel("Category")
plt.tight_layout() # adjust both labels and graph to fit in the figure
plt.savefig(f"{CHARTS_DIR}fig1_category.png", dpi=150) # dot per inch
plt.close()

# TODO 26: Chart 2 - Bills by month
by_month = full.groupby("month").size()
plt.figure(figsize=(8, 4.5))
by_month.plot(kind="line", marker="o", color=BLUE)
plt.title("Bills by month")
plt.xlabel("Month")
plt.ylabel("Number of bills")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}fig2_month.png", dpi=150)
plt.close()

# TODO 27: Chart 3 - Bills by day of the week (Monday to Sunday)
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# counts no. of bills in each day and then reorder by mon, tue, wed.. 
by_day = full["weekday"].value_counts().reindex(day_order)

# set orange color for sat, sun, blue collor for weekdays and return as list
bar_colors = [ORANGE if d in ("Saturday", "Sunday") else BLUE for d in day_order]

plt.figure(figsize=(8, 4.5))
plt.bar(by_day.index, by_day.values, color=bar_colors)
plt.title("Bills by day of the week")
plt.xlabel("Weekday")
plt.ylabel("Number of bills")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}fig3_weekday.png", dpi=150)
plt.close()

# TODO 28: Chart 4 - How customers pay
pay = full["payment_mode"].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(pay.values, labels=pay.index, autopct="%1.0f%%", startangle=90)
plt.title("How customers pay")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}fig4_payment.png", dpi=150)
plt.close()

# TODO 29: Insights for the owner's memo
medicine_revenue = full.groupby("medicine_name")["amount"].sum().sort_values(ascending=False)
top_category = by_category.idxmax()
weekend_share = full["weekend"].mean()
digital_share = full["digital"].mean()

cold_mask = full["category"] == "Cold and Cough"
cold_months = full["month"].isin([10, 11, 12, 1])
cold_season = cold_mask[cold_months].mean()
cold_rest = cold_mask[~cold_months].mean()

members = (
    full.groupby("is_member")
    .agg(
        customers=("customer_id", "nunique"),
        bills=("bill_id", "count"),
    )
)
members["bills_per_customer"] = members["bills"] / members["customers"]

print("Top category:", top_category)
print(f"Weekend share: {weekend_share:.0%}")
print(f"Digital share: {digital_share:.0%}")
print(f"Cold & Cough share (Oct-Jan): {cold_season:.0%} vs other months: {cold_rest:.0%}")
print("\nMedicine revenue:\n", medicine_revenue)

# ======================================================================
# DAY 4 - Machine Learning
# ======================================================================

# TODO 30: Linear Regression - Predict bill amount
X_reg = full[["unit_price", "age", "member", "weekend"]]
y_reg = full["amount"]

X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
    X_reg, y_reg, test_size=0.25, random_state=42
)

reg = LinearRegression()
# y = c1(age) + c2(unit_price) + c3(member) + c4(weekend) + c0
# y = c1(age) + c2(unit_price) + c3(member) + c4(weekend) + c0
reg.fit(X_train_reg, y_train_reg)
y_pred_reg = reg.predict(X_test_reg)

r2 = r2_score(y_test_reg, y_pred_reg)

# how well the model predicts than average
# if r2 score = 1, the model predicts all values correctly
# < 1, the model predcits few things correctly better than average
# = 0, < 0, - the model predicts worst than average 


# how well the model predicts than average
# if r2 score = 1, the model predicts all values correctly
# < 1, the model predcits few things correctly better than average
# = 0, < 0, - the model predicts worst than average 

error = mean_absolute_error(y_test_reg, y_pred_reg)


guess = [y_train_reg.mean()] * len(y_test_reg)




guess_error = mean_absolute_error(y_test_reg, guess)

print("\nTODO 30 - LINEAR REGRESSION")
print(f"R2 Score: {r2:.2f}")
print(f"Model Error: Rs {error:.2f}")
print(f"Plain Guess Error: Rs {guess_error:.2f}")


# TODO 31: Decision Tree - Will the customer pay digitally?
from sklearn.tree import export_text
X_clf = full[["age", "amount", "member", "weekend"]]  
y_clf = full["digital"]

X_train_clf, X_test_clf, y_train_clf, y_test_clf = train_test_split(
    X_clf, y_clf, test_size=0.25, random_state=42
)

tree = DecisionTreeClassifier(max_depth=3, random_state=42)
# random state - tell the which column to take when creating branch if entropy is same

tree.fit(X_train_clf, y_train_clf)

print(export_text(tree, feature_names=list(X_clf.columns)))


y_pred_tree = tree.predict(X_test_clf)



acc = accuracy_score(y_test_clf, y_pred_tree)
# correct prediction / total prediction

# baseline accuracy (always predict the most common class) 
# if digital is more than 50% of the time, then baseline is digital, else baseline is not digital
mean = y_test_clf.mean()
baseline = max(mean, 1 - mean)


# correct prediction / total prediction

# baseline accuracy (always predict the most common class) 
# if digital is more than 50% of the time, then baseline is digital, else baseline is not digital
mean = y_test_clf.mean()
baseline = max(mean, 1 - mean)


cm = confusion_matrix(y_test_clf, y_pred_tree)
"""
         | predict 0 | predict 1 |
actual 0 |  25       | 5         |
acutal 1 |  10       | 60        |
"""

"""
         | predict 0 | predict 1 |
actual 0 |  25       | 5         |
acutal 1 |  10       | 60        |
"""


print("\nTODO 31 - DECISION TREE")
print(f"Accuracy: {acc:.2f} | Baseline: {baseline:.2f}")
print("Confusion Matrix:\n", cm)


# TODO 32: Random Forest - Stronger model on the same question
forest = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
forest.fit(X_train_clf, y_train_clf)
y_pred_forest = forest.predict(X_test_clf)

acc_forest = accuracy_score(y_test_clf, y_pred_forest)
importance = pd.Series(forest.feature_importances_, index=X_clf.columns).sort_values(ascending=False).round(2)

print("\nTODO 32 - RANDOM FOREST")
print(f"Forest Accuracy: {acc_forest:.2f} | Tree Accuracy: {acc:.2f} | Baseline: {baseline:.2f}")
print("Feature Importance:\n", importance)


# TODO 33: K-Means Clustering - Find the customer groups
people = (
    full.groupby("customer_id")
    .agg(
        bills=("bill_id", "count"),
        quantity=("quantity", "sum"),
        spent=("amount", "sum"),
    )
    .reset_index()
)

print(people.head())
print(people.head())
scaler = StandardScaler()
people_scaled = scaler.fit_transform(people[["bills", "quantity", "spent"]])

print("\nScaled data (first 5 rows):\n", people_scaled[:5])


print("\nScaled data (first 5 rows):\n", people_scaled[:5])


kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
people["cluster"] = kmeans.fit_predict(people_scaled)

print(people.head())

# Sort clusters by average
#  spend (lowest -> highest) and map names
print(people.head())

# Sort clusters by average
#  spend (lowest -> highest) and map names
cluster_order = people.groupby("cluster")["spent"].mean().sort_values().index.tolist()
segment_names = {
    cluster_order[0]: "Occasional",
    cluster_order[1]: "Steady",
    cluster_order[2]: "Regulars",
}
people["segment"] = people["cluster"].map(segment_names)

segments = (
    people.groupby("segment")
    .agg(
        customers=("customer_id", "count"),
        avg_bills=("bills", "mean"),
        avg_spent=("spent", "mean"),
    )
    .sort_values("avg_spent")
    .round({"avg_bills": 1, "avg_spent": 0})
)

print("\nTODO 33 - CUSTOMER SEGMENTS")
print(segments)


# TODO 34: One results table for the owner
results = pd.DataFrame(
    [
        ["Linear Regression (bill amount)", f"Rs {error:.0f} error (R2 {r2:.2f})", f"Rs {guess_error:.0f} error"],
        ["Decision Tree (digital pay)", f"{acc:.2f} accuracy", f"{baseline:.2f} accuracy"],
        ["Random Forest (digital pay)", f"{acc_forest:.2f} accuracy", f"{baseline:.2f} accuracy"],
    ],
    columns=["model", "result", "plain_guess"],
)

print("\nTODO 34 - MODEL RESULTS SUMMARY")
print(results.to_string(index=False))

# ======================================================================
# DAY 5 - GenAI and Verification
# ======================================================================


# TODO 35 - Hide phone numbers in text

#%%
import re # regular expression (regex)

def mask_text(text):
    # pattern, replace, source text
    # r - raw string - removing escape character
    # \d - decimal number 0 - 9
    # {10} - repetiton
    return re.sub(r'\b\d{10}\b', 'XXXXXXXXXX', str(text)) # substitution

#%%
# TODO 36 - Build prompt
def build_prompt(role, task, context, data, output_format, limits):
    return (
        f"ROLE: {role}\n"
        f"TASK: {task}\n"
        f"CONTEXT: {context}\n"
        f"DATA:\n{data}\n"
        f"FORMAT: {output_format}\n"
        f"LIMITS: {limits}"
    )


#%%
# TODO 37 - API switch and ask_llm function

USE_API = True

def ask_llm(prompt, pasted_answer=""):
    if USE_API:
        
        from openai import OpenAI
        client = OpenAI(
            api_key=os.environ.get("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1/",
        )

        response = client.responses.create(
            input=prompt,
            model="openai/gpt-oss-20b",
        )
        return response.output_text

    else:
        print("\nCopy this prompt into a chatbot:\n")
        print(prompt)

        return pasted_answer


# TODO 38 - What do customers complain about?
# returns as series
safe_reviews = reviews["review_text"].apply(mask_text)
# " ".join([list])

reviews_block = "\n".join(safe_reviews)

prompt_complaints = build_prompt(
    role="You are a Data analyst for CarePlus Pharmacy",
    context="CarePlus Pharmacy customer feedback from 2025.",
    task="Count customer complaints by theme across all reviews.",
    data=reviews_block,
    output_format="One line per theme: stock, billing, delivery, price (with exact counts).",
    limits="Use ONLY the provided reviews. Do not invent or estimate numbers.",
)

# Paste the chatbot's response inside the triple quotes below after running once
pasted_answer = """stock 6  
billing 6  
delivery 5  
price 3"""

ai_complaint_response = ask_llm(prompt_complaints, pasted_answer)

print("\nAI Complaint Analysis:")
print(ai_complaint_response)

# Lazy one-line prompt for comparison
lazy_prompt = f"Summarize these reviews:\n{reviews_block}"

pasted_answer = """**Overall Themes from the Reviews**

| Issue | Frequency | Key Points |
|-------|-----------|------------|
| **Delivery & Home Service** | 5 mentions | Delivery was promised but never arrived; no home‑delivery option, causing difficulty for elderly customers. |
| **Stock Availability** | 7 mentions | Vitamins and specific medicines (e.g., cough syrup) are repeatedly out of stock or short‑supply. |
| **Checkout Experience** | 5 mentions | Long queues at the billing counter, especially in the evenings; some customers waited 25 minutes for their bill. |
| **Pricing** | 4 mentions | Prices for vitamins and certain items are considered high or higher than nearby shops. |
| **Discounts & Loyalty** | 4 mentions | Positive comments about discounts via the CarePlus card. |
| **Store Environment & Staff** | 7 mentions | Clean, well‑organized shelves; staff consistently described as friendly, polite, quick, and helpful. |
| **Communication** | 4 mentions | Calls were requested for follow‑up; a pharmacist explained things clearly. |

**Bottom Line:**  
Customers appreciate the store’s clean layout and courteous staff, and they value the CarePlus discount program. However, they frequently experience delivery failures, stock shortages (particularly vitamins), high prices for some items, and long checkout lines—all of which negatively impact overall satisfaction. Improving delivery reliability, restocking key products, and streamlining the billing process would address the most common complaints."""

ai_lazy_reply = ask_llm(lazy_prompt, pasted_answer)

print("\nLazy Prompt:")
print(ai_lazy_reply)


# TODO 39 - Check AI against the data
review_text_lower = reviews["review_text"].fillna("").str.lower()

# (bad reviews count / total reviews count) * 100

unhappy = round((reviews["rating"] <= 2).mean() * 100)

stock = review_text_lower.str.contains(r"\bstock\b", regex=True).sum()

billing = review_text_lower.str.contains(
    r"queue|waited|bill", regex=True
).sum()

delivery = review_text_lower.str.contains(
    r"\bdelivery\b", regex=True
).sum()

price = review_text_lower.str.contains(
    r"costlier|prices", regex=True
).sum()

verified_results = {
    "Unhappy reviews (%)": unhappy,
    "Stock complaints": stock,
    "Billing complaints": billing,
    "Delivery complaints": delivery,
    "Price complaints": price
}

print("\nAI Answer:")
print(ai_complaint_response)

print("\nVerified Pandas Results:")
# items() - key, value
for theme, count in verified_results.items():
    print(f"{theme}: {count}")


# TODO 40 - One SMS for each customer group

pasted_sms = {
    "Occasional": "10% off on all vitamins & free delivery on orders > Rs 500. Shop at CarePlus!",
    "Steady": "Get 10% off all vitamins + free home delivery on orders over Rs 500. Shop now at CarePlus Pharmacy!",
    "Regulars": "Get 10% off on vitamins & free home delivery on orders above Rs 500. Thank you!",
}

sms = {}

for seg_name, row in segments.iterrows():
    prompt_sms = build_prompt(
        role="Marketing manager at CarePlus Pharmacy",
        task=f"Write one short promotional SMS for the {seg_name} customer group.",
        context=f"{seg_name} customers buy an average of {row['avg_bills']} times a year and spend Rs {row['avg_spent']:.0f} on average.",
        data=f"Segment: {seg_name}, Avg Bills: {row['avg_bills']}, Avg Spend: Rs {row['avg_spent']:.0f}",
        output_format="A single plain-text SMS message.",
        limits="Maximum 160 characters. Only offer 10% off on vitamins and free home delivery above Rs 500. No phone numbers, no medical advice, and no other promises.",
    )

    msg = ask_llm(prompt_sms, pasted_sms[seg_name])
    sms[seg_name] = msg

    length_status = "OK" if len(msg) <= 160 else f"TOO LONG ({len(msg)} chars)"
    print(f"[{seg_name}] ({len(msg)} chars - {length_status}): {msg}")


# TODO 41 - Reply to an unhappy customer

worst = reviews[
    reviews["review_text"].str.contains(
        "out of stock", case=False, na=False # if there is Nan, it returns false
    )
].iloc[0]

safe_worst = mask_text(worst["review_text"])

prompt_reply = build_prompt(
    role="You are a polite customer service representative at CarePlus Pharmacy.",
    task="Write a response to this unhappy customer.",
    context="The customer complained about an item being out of stock.",
    data=safe_worst,
    output_format=(
        "Write exactly three sentences: "
        "say sorry, explain what we will do, "
        "and invite the customer to visit again."
    ),
    limits="Be polite. Do not promise a refund or make unsupported promises."
)

pasted_reply = (
    "We sincerely apologize for the inconvenience caused by the item being out of stock during your visit. "
    "We are updating our inventory tracking to reorder fast-moving medicines earlier so shelves stay stocked. "
    "We warmly invite you to visit CarePlus Pharmacy again soon so we can serve you better."
)

ai_reply = ask_llm(prompt_reply, pasted_reply)

print("\nCustomer Complaint:")
print(safe_worst)

print("\nCustomer Service Reply:")
print(ai_reply)

# TODO 42 - The owner's memo

# store the medicine name with the lowest revenue
# select minimum revenue value and return its index (medicine name)
quiet_medicine = medicine_revenue.idxmin()

# Find the 3 busiest months based on number of bills
# [1, 12, 11]
months = (
    full.groupby("month")["bill_id"]
    .count()
    .sort_values(ascending=False)
    .head(3)
    .index
    .tolist()
)

# Convert month numbers into month names
month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

# "Januray, December, November"
months = ", ".join(month_names[month] for month in months)

# Build the owner's memo
memo = f"""
CAREPLUS PHARMACY - OWNER'S MEMO

REVENUE WE CAN TRUST

The cleaned data shows a trusted revenue of Rs {pandas_total:,.0f}
from {len(bills_clean)} bills. The original notebook showed Rs {raw_total:,.0f}.
The difference is due to duplicate bills in the original data.


DECISION 1 - WHAT TO FIX FIRST

Customer reviews show that stock problems and billing queues are the
top complaints, with {stock} stock complaints and {billing} billing
complaints. We should reorder fast-moving medicines earlier and
consider opening a second billing counter during busy evening hours.

DECISION 2 - HOW TO STOCK FOR THE SEASON

Cold and Cough products account for {cold_season:.0f}% of bills from October to
January, compared with {cold_rest:.0f}% during the other months. We should increase
Cold and Cough stock before October. Weekends account for
{weekend_share:.0f}% of bills, so we should also prepare sufficient
stock and staff for weekends.

The three busiest months are {months}. The medicine with the lowest
revenue is {quiet_medicine}, earning only Rs {medicine_revenue[quiet_medicine]}. We should keep
less stock of this medicine and monitor its demand.

DECISION 3 - HOW TO GROW THE CAREPLUS CARD

CarePlus Card members make an average of 5.7 purchases per year,
compared with 2.7 purchases by non-members. We should encourage more
customers to join the CarePlus Card by offering it at the billing
counter and explaining its benefits.

HOW MUCH SHOULD WE TRUST THE MODELS?

The bill amount estimator has a typical error of about Rs 77, while
the cash-or-digital payment model is 75% accurate. These models are
useful hints, not facts, because they were trained on only 400
synthetic bills.

CONCLUSION

We should prioritize stock availability and billing speed, prepare
for seasonal and weekend demand, and grow CarePlus Card membership.
These decisions are supported by the cleaned data and verified
analysis.
"""

# Save the memo in the output folder
os.makedirs("output", exist_ok=True)

with open("output/owner_memo.txt", "w") as file:
    file.write(memo)

print("Owner's memo saved successfully.")

# TODO 43 - Final check

required_files = [
    "charts/fig1_category.png",
    "charts/fig2_month.png",
    "charts/fig3_weekday.png",
    "charts/fig4_payment.png",
    "output/owner_memo.txt"
]

print("\nFINAL FILE CHECK")

for file_path in required_files:
    status = "DONE" if os.path.exists(file_path) else "MISSING"
    print(f"{file_path}: {status}")