import sqlite3
import datetime

DB_FILE = 'case_queries.db'

def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS queries (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            case_type TEXT,
                            case_number TEXT,
                            filing_year TEXT,
                            query_time TEXT
                        )''')
        conn.execute('''CREATE TABLE IF NOT EXISTS responses (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            raw_html TEXT,
                            query_id INTEGER,
                            FOREIGN KEY (query_id) REFERENCES queries(id)
                        )''')

def log_query_and_response(case_type, case_number, filing_year, raw_html):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO queries (case_type, case_number, filing_year, query_time) VALUES (?, ?, ?, ?)",
                       (case_type, case_number, filing_year, datetime.datetime.now().isoformat()))
        query_id = cursor.lastrowid
        cursor.execute("INSERT INTO responses (raw_html, query_id) VALUES (?, ?)", (raw_html, query_id))
        conn.commit()

init_db()
