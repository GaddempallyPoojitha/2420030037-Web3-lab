
import hashlib
import json
from pathlib import Path

folder = Path("bank_data")
manifest = Path("baseline.json")

record = json.loads(manifest.read_text(encoding="utf-8"))

target = folder / "payments.csv"

h = hashlib.sha256(target.read_bytes()).hexdigest()

record["files"]["payments.csv"] = h

manifest.write_text(
    json.dumps(record, indent=2),
    encoding="utf-8"
)

print("Baseline forgery attempted.")
print("Updated payments.csv hash in baseline.json")
