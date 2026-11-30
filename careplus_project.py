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
matplotlib.use("Agg")
import matplotlib.pyplot as plt # Save charts as image files instead of opening windows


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



# %%
# ---- d1_basics (Python) ----
# TODO 4: Declare venue (str), unit_price (int), quantity (int), is_member (bool), name (str) and subtotal = unit_price x quantity.
#         Values: CarePlus, 150, 2, True, Arjun (Vitamin C Tablets, 2 packs). Print one sentence with an f-string.


# %%
# ---- d1_decisions (if / for / while) ----
# TODO 5: For the bill totals 150, 360 and 800 print Small bill (< 200), Medium bill (< 500) or Large bill (if / elif / else).


# TODO 6: Declare packs = 40 and weeks = 0. With a while loop (4 packs sold per week) count the weeks until packs reach 6 or fewer.
# Expected: Reorder Vitamin C after 9 weeks



# %%
# ---- d1_collections (list, tuple, dict, set) ----
# TODO 7: Declare cart (list of (medicine, unit_price, quantity) tuples), prices (dict) and categories (set) for
#         Pain Relief Tablets: 45 x 2 packs and Vitamin C Tablets: 150 x 1 pack (categories: Pain and Fever, Vitamins, Pain and Fever).
#         Declare expensive (list comprehension: medicines priced above 100 a pack). Print the results.


# %%
# ---- d1_function ----
# TODO 8: Write the function calculate_bill(unit_price, quantity, is_member=False).
#         It returns the bill total. CarePlus Card members get 10% off, rounded to a whole rupee.
# Expected: member bill 270 | guest bill 300


# %%
# ---- d1_csv (files, try/except) : the FIRST of the three totals ----
# TODO 9: Open data/bills_2024.csv (it does not exist) inside try / except so the program does not crash.


# TODO 10: Read data/bills.csv with csv.DictReader. Declare raw_total (all rows) and python_total (each bill_id counted once).
# Expected: Raw total 85345 | PYTHON TOTAL 83825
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