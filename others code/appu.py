# TODO 9 Open data/bills_2024.csv (it does not exist) inside try / except so the program does not crash.
# #try:
 #   with open("Data/bills.csv", "r") as file:
  #      print(file.read())

#except FileNotFoundError:
 #   print("File not found!")


# TODO 14 - Look at the data

# Question 1: Find suspicious quantities
query1 = """
SELECT bill_id, bill_date, quantity, amount
FROM bills
WHERE quantity > 5
ORDER BY quantity DESC
LIMIT 5;
"""

suspicious_bills = pd.read_sql_query(query1, conn)

print("\nSuspicious quantity bills:")
print(suspicious_bills)


# Question 2: Count customers with missing age
query2 = """
SELECT COUNT(*)
FROM customers
WHERE age IS NULL;
"""

missing_age_count = pd.read_sql_query(query2, conn)

print("\nCustomers with missing age:")
print(missing_age_count)