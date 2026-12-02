## todo 3
import os

files = sorted(os.listdir("data"))

print(files)
## todo 5
bill_totals = [150, 360, 800]

for amount in bill_totals:
    if amount < 200:
        print("Small bill")
    elif amount < 500:
        print("Medium bill")
    else:
        print("Large bill")

## todo 7
# List of tuples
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
    "Vitamins"
}

# List comprehension
expensive = [medicine for medicine, price in prices.items() if price > 100]

# Print results
print("Cart:", cart)
print("Prices:", prices)
print("Categories:", categories)
print("Expensive Medicines:", expensive)


##Day 2 Todo 11:
def mask_phone(phone):
    return "XXXXXX" + phone[-4:]
    print(mask_phone("0000557549"))
##Todo 12:
import pandas as pd
import sqlite3
raw_db = sqlite3.connect("careplus_raw.db")

raw_db.execute("PRAGMA foreign_keys = ON")
##Todo 13:
def q(title, sql, db=raw_db):
    result = pd.read_sql(sql, db)

    print("\n", title)
    print(result.head(10).to_string(index=False))

    return result
    q("All Medicines", "SELECT * FROM medicines")
##Todo 14:
q("Suspicious Quantity",
  """
  SELECT bill_id, bill_date, quantity, amount
  FROM bills
  WHERE quantity > 5
  ORDER BY quantity DESC
  LIMIT 5
  """)
  q("Customers with Missing Age",
  """
  SELECT COUNT(*) AS missing_age
  FROM customers
  WHERE age IS NULL
  """)
  ##Todo 15:
  q("Total Bills, Revenue and Average",
  """
  SELECT
      COUNT(*) AS bills,
      SUM(amount) AS revenue,
      AVG(amount) AS average
  FROM bills
  """)
  q("Bills by Payment Mode",
  """
  SELECT
      payment_mode,
      COUNT(*) AS bills
  FROM bills
  GROUP BY payment_mode
  ORDER BY payment_mode
  """)
  ##Todo 16:
  q("Revenue by Medicine Category",
  """
  SELECT
      m.category,
      SUM(b.amount) AS revenue
  FROM bills b
  JOIN medicines m
      ON b.medicine_id = m.medicine_id
  GROUP BY m.category
  ORDER BY revenue DESC
  """)
  ##Todo 17:
  q("Repeated Bill IDs",
  """
  SELECT
      bill_id,
      COUNT(*) AS copies
  FROM bills
  GROUP BY bill_id
  HAVING COUNT(*) > 1
  ORDER BY bill_id
  """)