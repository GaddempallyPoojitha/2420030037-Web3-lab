from chain import *

print("Original blockchain:")
print(validate_with_balances(chain))

# Create a new chain with an invalid transaction
first = mine(
    0,
    [tx("SYSTEM", "Ravi", 10)],
    "0" * 64
)

second = mine(
    1,
    [tx("Ravi", "Meena", 50)],
    first["hash"]
)

test_chain = [first, second]

print("\nAfter attempting to overspend:")
print(validate_with_balances(test_chain))