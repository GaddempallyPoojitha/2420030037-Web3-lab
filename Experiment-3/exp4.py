
from chain import *
import copy

# Check original blockchain
print("Original blockchain:")
print(validate(chain))

# Create a copy
tampered = copy.deepcopy(chain)

# Change transaction amount
tampered[1]["transactions"][0]["amount"] = 500

# Check modified blockchain
print("\nAfter tampering:")
print(validate(tampered))
