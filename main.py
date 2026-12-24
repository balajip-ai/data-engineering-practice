import csv

with open("data/claims.csv", "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

print("Total Records:", len(records))
