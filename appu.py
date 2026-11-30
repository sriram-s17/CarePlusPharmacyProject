try:
    with open("Data/bills.csv", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found!")