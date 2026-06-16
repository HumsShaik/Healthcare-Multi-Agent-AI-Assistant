import pandas as pd
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

csv_path = os.path.join(BASE_DIR, "data", "raw", "patients.csv")
db_path = os.path.join(BASE_DIR, "database", "healthcare.db")

df = pd.read_csv(csv_path)

conn = sqlite3.connect(db_path)

df.to_sql("patients", conn, if_exists="replace", index=False)

conn.close()

print("Healthcare database created successfully.")
print(f"Rows loaded: {len(df)}")