
from pathlib import Path

file_path = Path("bank_data/payments.csv")

content = file_path.read_text(encoding="utf-8")

content = content.replace("1000", "7777")

file_path.write_text(content, encoding="utf-8")

print("Tampering performed: payment amount changed.")
