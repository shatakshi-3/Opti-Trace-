import pandas as pd
from database import connect

def calculate_burn_rate():
    conn = connect()
    df = pd.read_sql_query("""
        SELECT item_id, quantity, timestamp
        FROM stock_logs
        WHERE action='OUT'
    """, conn)

    if df.empty:
        return {}

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    burn = df.groupby('item_id').resample('D', on='timestamp').sum().reset_index()
    burn_rate = burn.groupby('item_id')['quantity'].mean()

    conn.close()
    return burn_rate.to_dict()

def restock_alerts():
    conn = connect()
    cur = conn.cursor()
    burn_rate = calculate_burn_rate()

    cur.execute("""
        SELECT i.item_id, i.item_name, i.safety_stock, inv.quantity
        FROM items i
        JOIN inventory inv ON i.item_id = inv.item_id
    """)

    for item_id, name, safety, qty in cur.fetchall():
        rate = burn_rate.get(item_id, 0)
        days_left = qty / rate if rate > 0 else 999

        if qty <= safety:
            print(f"🚨 RESTOCK NOW: {name}")
        elif days_left < 7:
            print(f"⚠️ {name} may run out in {days_left:.1f} days")

    conn.close()
