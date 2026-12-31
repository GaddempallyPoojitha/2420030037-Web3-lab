
from pathlib import Path

demo = Path("bank_data")
demo.mkdir(exist_ok=True)

files = {
    "payments.csv": "txn_id,payee,amount\nT001,Ravi,1000\nT002,Meena,2500\n",
    "config.ini": "[server]\nport=8443\ndebug=false\n",
    "readme.txt": "End-of-day batch files.\n"
}

for name, content in files.items():
    (demo / name).write_bytes(content.encode())

print("Created", len(files), "files in", demo)
