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