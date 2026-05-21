import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "store.db")

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS stores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            address TEXT,
            city TEXT,
            phone TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            barcode TEXT PRIMARY KEY,
            name TEXT,
            category TEXT,
            brand TEXT,
            price REAL,
            ingredients TEXT,
            calories INTEGER,
            protein REAL,
            sugar REAL,
            fat REAL,
            nutrition_grade TEXT,
            image_url TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            store_id INTEGER,
            barcode TEXT,
            aisle TEXT,
            row_number TEXT,
            stock INTEGER,
            FOREIGN KEY (store_id) REFERENCES stores(id),
            FOREIGN KEY (barcode) REFERENCES products(barcode)
        )
    ''')

    conn.commit()
    conn.close()

def get_product_by_barcode(barcode):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE barcode = ?", (barcode,))
    row = cursor.fetchone()
    conn.close()
    return row

def get_inventory_by_barcode(barcode):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT s.name, s.address, s.city, s.phone, i.aisle, i.row_number, i.stock
        FROM inventory i
        JOIN stores s ON i.store_id = s.id
        WHERE i.barcode = ?
    ''', (barcode,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_all_products():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_all_stores():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM stores")
    rows = cursor.fetchall()
    conn.close()
    return rows