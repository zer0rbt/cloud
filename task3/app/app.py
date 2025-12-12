import psycopg2
import time
import os
from psycopg2 import OperationalError

HOST = 'db'
USER = os.getenv('POSTGRES_USER')
PASSWORD = os.getenv('POSTGRES_PASSWORD')
DB = os.getenv('POSTGRES_DB')

max_retries = 30
retry_delay = 2

conn = None
for attempt in range(max_retries): # Code to ensure that db is online when the app starts
    try:
        conn = psycopg2.connect(host=HOST, database=DB, user=USER, password=PASSWORD)
        break
    except OperationalError:
        if attempt < max_retries - 1:
            time.sleep(retry_delay)
            continue
        else:
            exit(1)

try:
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS results (id SERIAL PRIMARY KEY, note VARCHAR(50), run_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP);")
    cur.execute("INSERT INTO results (note) VALUES ('Новая запись в БД.');")
    conn.commit()
    print("Новая запись в БД.")
    cur.execute("SELECT run_time, note FROM results ORDER BY run_time DESC;")
    print("\nВСЕ ЗАПИСИ ИЗ БД:")
    print("---")
    for row in cur.fetchall():
        print(f"[{row[0].strftime('%H:%M:%S')}] {row[1]}")
    print("---")
except Exception as e:
    print(e)
finally:
    if 'conn' in locals() and conn:
        conn.close()