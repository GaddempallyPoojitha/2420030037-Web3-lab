
import hashlib

message1 = "Pay Rs 1000 to Ravi"
message2 = "Pay Rs 9000 to Ravi"

hash1 = hashlib.sha256(message1.encode()).digest()
hash2 = hashlib.sha256(message2.encode()).digest()

changed_bits = sum(
    bin(a ^ b).count("1")
    for a, b in zip(hash1, hash2)
)

print("Original message:", message1)
print("Modified message:", message2)
print("Bits changed:", changed_bits, "of 256")
print("Percentage changed:", f"{changed_bits / 256:.1%}")
