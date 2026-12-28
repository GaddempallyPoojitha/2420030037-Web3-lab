from chain import *

# Add Block 3 with two transactions
new_transactions = [
    tx("Asha", "Meena", 10),
    tx("Meena", "Ravi", 5)
]

new_block = mine(
    3,
    new_transactions,
    chain[-1]["hash"]
)

chain.append(new_block)

# Display the updated blockchain
print("Updated Blockchain:")
show(chain)

# Validate the blockchain
print("\nValidation Result:")
print(validate(chain))