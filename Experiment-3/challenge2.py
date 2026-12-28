from chain import *

print("Original blockchain:")
print(validate(chain))

# Delete Block 1
del chain[1]

print("\nAfter deleting Block 1:")
print(validate(chain))