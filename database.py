import sqlite3

DB_NAME = "optitrace.db"

def connect():
    return sqlite3.connect(DB_NAME)

def setup_database():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT,
        role TEXT DEFAULT 'worker'
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS items (
        item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        sku TEXT UNIQUE,
        item_name TEXT,
        category TEXT,
        safety_stock INTEGER DEFAULT 10
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS bins (
        bin_id INTEGER PRIMARY KEY AUTOINCREMENT,
        aisle INTEGER,
        shelf TEXT,
        bin_number INTEGER
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS inventory (
        inventory_id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_id INTEGER,
        bin_id INTEGER,
        quantity INTEGER
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS stock_logs (
        log_id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_id INTEGER,
        user_id INTEGER,
        action TEXT,
        quantity INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    conn.commit()
    conn.close()
