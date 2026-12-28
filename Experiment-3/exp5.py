
from chain import *
import time

transactions = [tx("Asha", "Ravi", 10)]
previous_hash = "0" * 64

for difficulty in [2, 3, 4]:

    start = time.time()

    block = mine(
        1,
        transactions,
        previous_hash,
        difficulty
    )

    elapsed = time.time() - start

    print("Difficulty:", difficulty)
    print("Nonce:", block["nonce"])
    print("Hash:", block["hash"])
    print("Time:", round(elapsed, 4), "seconds")
    print("--------------------------")
