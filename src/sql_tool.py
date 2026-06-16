import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "database", "healthcare.db")


def run_sql_query(query):
    conn = sqlite3.connect(DB_PATH)

    try:
        result = pd.read_sql_query(query, conn)
        return result
    except Exception as e:
        return str(e)

    finally:
        conn.close()


if __name__ == "__main__":

    query = """
    SELECT condition,
           COUNT(*) AS patient_count
    FROM patients
    GROUP BY condition
    """

    result = run_sql_query(query)

    print(result)