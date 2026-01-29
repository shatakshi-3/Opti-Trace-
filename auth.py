import hashlib
from database import connect

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    conn = connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, hash_password(password)))
    conn.commit()
    conn.close()

def login_user(username, password):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT user_id, password_hash FROM users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()

    if row and row[1] == hash_password(password):
        return row[0]
    return None
