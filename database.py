import sqlite3


def get_connection():
    return sqlite3.connect(
        "store.db",
        check_same_thread=False
    )

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    price REAL NOT NULL,
    quantity INTEGER NOT NULL
)

""")

conn.commit()

def insert_data(id, product_name, price, quantity):
    query = '''INSERT INTO products (id, product_name, price, quantity)
    Values (?, ?, ?, ?) '''
    cursor.execute(query,(id, product_name, price, quantity))
    conn.commit()
    return cursor.lastrowid


def get_item(item_id):
    query = "SELECT * FROM items WHERE id=?"
    cursor.execute(query, (item_id,))
    return cursor.fetchone()


def get_all_items():
    query = "SELECT * FROM items"
    cursor.execute(query)
    return cursor.fetchall()


def delete_item(item_id):
    query = "DELETE FROM items WHERE id=?"
    cursor.execute(query, (item_id,))
    conn.commit()
    return cursor.rowcount


def update_record(id, product_name, price, quantity):
    query = """UPDATE products set product_name=?, price=?, quantity=? WHERE id=?"""
    cursor.execute(query, (product_name, price, quantity, id))
    conn.commit()
    return cursor.rowcount
