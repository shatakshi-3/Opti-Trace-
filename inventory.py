from database import connect

def update_stock(sku, user_id, action, qty):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT item_id FROM items WHERE sku=?", (sku,))
    item = cur.fetchone()

    if not item:
        print("❌ Item not found!")
        return

    item_id = item[0]

    if action == "OUT":
        cur.execute("UPDATE inventory SET quantity = quantity - ? WHERE item_id=?", (qty, item_id))
    else:
        cur.execute("UPDATE inventory SET quantity = quantity + ? WHERE item_id=?", (qty, item_id))

    cur.execute("INSERT INTO stock_logs (item_id, user_id, action, quantity) VALUES (?, ?, ?, ?)",
                (item_id, user_id, action, qty))

    conn.commit()
    conn.close()
    print("📦 Stock Updated & Logged")
