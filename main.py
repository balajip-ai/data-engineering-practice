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

# Missing Value Validation

missing_records = [
    row for row in records
    if not row["CLAIM_ID"].strip()
    or not row["MEMBER_ID"].strip()
    or not row["PAYER_NAME"].strip()
]

print("Missing Value Records:", len(missing_records))

if len(missing_records) == 0:
    print("Missing Value Validation: PASS")
else:
    print("Missing Value Validation: FAIL")
    raise SystemExit(1)

# Claim Amount Validation

invalid_amounts = [
    row for row in records
    if float(row["CLAIM_AMOUNT"]) <= 0
]

print("Invalid Amount Records:", len(invalid_amounts))

if len(invalid_amounts) == 0:
    print("Claim Amount Validation: PASS")
else:
    print("Claim Amount Validation: FAIL")
    raise SystemExit(1)

# Claim Status Validation

valid_statuses = ["PAID", "DENIED", "PENDING"]

invalid_statuses = [
    row for row in records
    if row["CLAIM_STATUS"] not in valid_statuses
]

print("Invalid Status Records:", len(invalid_statuses))

if len(invalid_statuses) == 0:
    print("Claim Status Validation: PASS")
else:
    print("Claim Status Validation: FAIL")
    raise SystemExit(1)
