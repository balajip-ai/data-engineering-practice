import csv

with open("data/claims.csv", "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

expected_count = 5
actual_count = len(records)

print("Expected Records:", expected_count)
print("Actual Records:", actual_count)

if actual_count == expected_count:
    print("Record Count Validation: PASS")
else:
    print("Record Count Validation: FAIL")
    raise SystemExit(1)
