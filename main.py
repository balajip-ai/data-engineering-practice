import csv

with open("data/claims.csv", "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

expected_count = 6
actual_count = len(records)

print("Expected Records:", expected_count)
print("Actual Records:", actual_count)

if actual_count == expected_count:
    print("Record Count Validation: PASS")
else:
    print("Record Count Validation: FAIL")
    raise SystemExit(1)

# Duplicate Validation

claim_ids = [row["CLAIM_ID"] for row in records]

duplicate_count = len(claim_ids) - len(set(claim_ids))

print("Duplicate Records:", duplicate_count)

if duplicate_count == 0:
    print("Duplicate Validation: PASS")
else:
    print("Duplicate Validation: FAIL")
    raise SystemExit(1)
