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