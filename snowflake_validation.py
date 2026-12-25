import os
import base64
import snowflake.connector
from cryptography.hazmat.primitives import serialization

# Decode private key
pem_key = base64.b64decode(
    os.environ["SNOWFLAKE_PRIVATE_KEY"].strip(),
    validate=True
)

# Check key format
print("PEM Header Valid:",
      pem_key.startswith(b"-----BEGIN ENCRYPTED PRIVATE KEY-----"))

print("PEM Footer Valid:",
      pem_key.rstrip().endswith(b"-----END ENCRYPTED PRIVATE KEY-----"))

# Decrypt private key
private_key = serialization.load_pem_private_key(
    pem_key,
    password=os.environ["SNOWFLAKE_PRIVATE_KEY_PASSPHRASE"].encode()
)

# Connect to Snowflake
with snowflake.connector.connect(
    account=os.environ["SNOWFLAKE_ACCOUNT"],
    user=os.environ["SNOWFLAKE_USER"],
    authenticator="SNOWFLAKE_JWT",
    private_key=private_key,
    warehouse="COMPUTE_WH",
    database="HEALTHCARE_DEV_DB",
    schema="RAW",
    role="CLAIMS_VALIDATION_ROLE"
) as conn:

    with conn.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM RAW_CLAIMS")
        result = cursor.fetchone()

        print("Snowflake Connection Successful")
        print("Total Records:", result[0])
