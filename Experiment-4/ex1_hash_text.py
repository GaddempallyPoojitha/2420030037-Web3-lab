
import hashlib

def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
messages = [
    "abc",
    "Pay Rs 1000 to Ravi",
    "Pay Rs 9000 to Ravi"
]
for message in messages:
    digest = sha256_text(message)
    print(f"Message: {message}")
    print(f"SHA-256: {digest}")
    print(f"Length: {len(digest)} hexadecimal characters")
    print()