
import hashlib
import sys

def sha256_file(path, chunk_size=65536):
    h = hashlib.sha256()

    with open(path, "rb") as file:
        while chunk := file.read(chunk_size):
            h.update(chunk)

    return h.hexdigest()


file_path = sys.argv[1]
print("SHA-256:", sha256_file(file_path))
