pem_key = base64.b64decode(
    os.environ["SNOWFLAKE_PRIVATE_KEY"].strip(),
    validate=True
)

print("PEM Header Valid:",
      pem_key.startswith(b"-----BEGIN ENCRYPTED PRIVATE KEY-----"))

print("PEM Footer Valid:",
      pem_key.rstrip().endswith(b"-----END ENCRYPTED PRIVATE KEY-----"))

private_key = serialization.load_pem_private_key(
    pem_key,
    password=os.environ["SNOWFLAKE_PRIVATE_KEY_PASSPHRASE"].encode()
)
