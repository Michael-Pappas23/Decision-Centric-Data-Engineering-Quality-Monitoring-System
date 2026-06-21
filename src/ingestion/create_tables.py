from pathlib import Path
import sqlite3

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DB_PATH = PROJECT_ROOT / "database" / "inventory.db"

print("PROJECT_ROOT =", PROJECT_ROOT)
print("DB_PATH =", DB_PATH)
print("DB EXISTS =", DB_PATH.exists())
print("PARENT EXISTS =", DB_PATH.parent.exists())

DB_PATH.touch(exist_ok=True)

print("AFTER TOUCH =", DB_PATH.exists())

conn = sqlite3.connect(str(DB_PATH))

print("CONNECTED")

conn.close()