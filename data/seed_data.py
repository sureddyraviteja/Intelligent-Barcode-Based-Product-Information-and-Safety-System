import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'backend', 'store.db')

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create tables if not exist
cursor.execute('''CREATE TABLE IF NOT EXISTS stores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT, address TEXT, city TEXT, phone TEXT)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS products (
    barcode TEXT PRIMARY KEY,
    name TEXT, category TEXT, brand TEXT, price REAL,
    ingredients TEXT, calories INTEGER, protein REAL,
    sugar REAL, fat REAL, nutrition_grade TEXT, image_url TEXT)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    store_id INTEGER, barcode TEXT,
    aisle TEXT, row_number TEXT, stock INTEGER)''')

# Stores
stores = [
    ("FreshMart Rajkot Central", "Station Road, Rajkot", "Rajkot", "9876543210"),
    ("FreshMart Rajkot West", "Kalawad Road, Rajkot", "Rajkot", "9876543211"),
    ("FreshMart Rajkot East", "Mavdi Road, Rajkot", "Rajkot", "9876543212"),
]
cursor.executemany("INSERT OR IGNORE INTO stores (name, address, city, phone) VALUES (?,?,?,?)", stores)

# Products
products = [
    ("511160056556", "Amul Butter", "Dairy", "Amul", 55.0, "Pasteurised Cream, Salt", 720, 1.0, 0.5, 81.0, "B", ""),
    ("1002", "Oats Biscuits", "Snacks", "Britannia", 30.0, "Oats, Wheat, Sugar, Butter", 450, 7.0, 12.0, 15.0, "C", ""),
    ("1003", "Brown Bread", "Bakery", "Harvest Gold", 45.0, "Whole Wheat Flour, Yeast, Salt", 240, 8.0, 3.0, 2.5, "A", ""),
    ("1004", "Protein Bar", "Health", "RiteBite", 80.0, "Whey Protein, Oats, Almonds, Honey", 220, 20.0, 8.0, 6.0, "A", ""),
    ("1005", "Coca Cola 500ml", "Beverages", "Coca Cola", 40.0, "Water, Sugar, CO2, Caramel Color", 210, 0.0, 53.0, 0.0, "E", ""),
    ("1006", "Greek Yogurt", "Dairy", "Epigamia", 65.0, "Skimmed Milk, Live Cultures", 100, 10.0, 5.0, 1.5, "A", ""),
    ("1007", "Almonds 100g", "Dry Fruits", "Happilo", 120.0, "Natural Almonds", 580, 21.0, 4.0, 50.0, "A", ""),
    ("1008", "Maggi Noodles", "Instant Food", "Nestle", 14.0, "Wheat Flour, Salt, Spices, Palm Oil", 350, 9.0, 2.0, 13.0, "D", ""),
    ("1009", "Sugar Free Cola", "Beverages", "Pepsi", 40.0, "Water, Aspartame, CO2, Caramel Color", 5, 0.0, 0.0, 0.0, "C", ""),
    ("1010", "Whole Milk 1L", "Dairy", "Amul", 58.0, "Whole Milk", 150, 8.0, 12.0, 8.0, "B", ""),
    ("1011", "Multigrain Atta 1kg", "Staples", "Aashirvaad", 75.0, "Wheat, Soy, Oats, Maize", 340, 12.0, 2.0, 2.0, "A", ""),
    ("1012", "Dark Chocolate", "Snacks", "Amul", 99.0, "Cocoa, Sugar, Milk Solids", 550, 5.0, 30.0, 35.0, "C", ""),
    ("1013", "Orange Juice 1L", "Beverages", "Tropicana", 99.0, "Orange Juice, Sugar, Vitamin C", 180, 1.0, 38.0, 0.0, "B", ""),
    ("1014", "Peanut Butter", "Health", "Pintola", 299.0, "Roasted Peanuts, Salt", 590, 25.0, 5.0, 50.0, "A", ""),
    ("1015", "Rice 5kg", "Staples", "India Gate", 350.0, "Basmati Rice", 360, 7.0, 0.5, 0.5, "B", ""),
    ("1016", "Whey Protein 1kg", "Health", "MuscleBlaze", 999.0, "Whey Protein, Cocoa, Soy Lecithin", 120, 25.0, 3.0, 2.0, "A", ""),
    ("1017", "Green Tea 25bags", "Beverages", "Tetley", 120.0, "Green Tea Leaves", 2, 0.0, 0.0, 0.0, "A", ""),
    ("1018", "Cornflakes 500g", "Breakfast", "Kelloggs", 180.0, "Corn, Sugar, Salt, Malt Flavour", 357, 7.0, 8.0, 1.0, "B", ""),
    ("1019", "Olive Oil 500ml", "Cooking", "Figaro", 350.0, "Extra Virgin Olive Oil", 884, 0.0, 0.0, 100.0, "A", ""),
    ("1020", "Digestive Biscuits", "Snacks", "McVities", 50.0, "Wheat Flour, Sugar, Vegetable Oil, Oats", 480, 7.0, 18.0, 20.0, "C", ""),
    ("1021", "Paneer 200g", "Dairy", "Amul", 90.0, "Milk, Citric Acid", 260, 18.0, 1.5, 20.0, "B", ""),
    ("1022", "Quinoa 500g", "Health", "Organic India", 399.0, "Organic Quinoa", 368, 14.0, 0.0, 6.0, "A", ""),
    ("1023", "Chips Masala", "Snacks", "Lays", 20.0, "Potato, Vegetable Oil, Spices, Salt", 536, 6.0, 0.5, 35.0, "D", ""),
    ("1024", "Honey 500g", "Health", "Dabur", 199.0, "Pure Honey", 304, 0.3, 82.0, 0.0, "B", ""),
    ("1025", "Soya Milk 1L", "Beverages", "So Good", 120.0, "Soya, Water, Sugar, Calcium", 54, 3.5, 4.0, 1.5, "A", ""),
]
cursor.executemany("""INSERT OR IGNORE INTO products 
    (barcode, name, category, brand, price, ingredients, calories, protein, sugar, fat, nutrition_grade, image_url)
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""", products)

# Inventory (each product in all 3 stores)
inventory = [
    (1, "1001", "Aisle A", "Row 1", 50), (2, "1001", "Aisle A", "Row 2", 30), (3, "1001", "Aisle A", "Row 1", 45),
    (1, "1002", "Aisle B", "Row 3", 80), (2, "1002", "Aisle B", "Row 1", 60), (3, "1002", "Aisle C", "Row 2", 70),
    (1, "1003", "Aisle C", "Row 2", 40), (2, "1003", "Aisle A", "Row 3", 25), (3, "1003", "Aisle B", "Row 1", 35),
    (1, "1004", "Aisle D", "Row 1", 30), (2, "1004", "Aisle D", "Row 2", 20), (3, "1004", "Aisle D", "Row 3", 15),
    (1, "1005", "Aisle E", "Row 2", 100),(2, "1005", "Aisle E", "Row 1", 90), (3, "1005", "Aisle E", "Row 2", 85),
    (1, "1006", "Aisle A", "Row 4", 45), (2, "1006", "Aisle A", "Row 3", 30), (3, "1006", "Aisle A", "Row 4", 40),
    (1, "1007", "Aisle F", "Row 1", 60), (2, "1007", "Aisle F", "Row 2", 50), (3, "1007", "Aisle F", "Row 1", 55),
    (1, "1008", "Aisle G", "Row 3", 120),(2, "1008", "Aisle G", "Row 1", 100),(3, "1008", "Aisle G", "Row 2", 90),
    (1, "1009", "Aisle E", "Row 3", 70), (2, "1009", "Aisle E", "Row 2", 60), (3, "1009", "Aisle E", "Row 3", 65),
    (1, "1010", "Aisle A", "Row 2", 80), (2, "1010", "Aisle A", "Row 1", 70), (3, "1010", "Aisle A", "Row 2", 75),
    (1, "1011", "Aisle H", "Row 1", 90), (2, "1011", "Aisle H", "Row 2", 80), (3, "1011", "Aisle H", "Row 1", 85),
    (1, "1012", "Aisle B", "Row 2", 55), (2, "1012", "Aisle B", "Row 3", 45), (3, "1012", "Aisle B", "Row 2", 50),
    (1, "1013", "Aisle E", "Row 4", 65), (2, "1013", "Aisle E", "Row 3", 55), (3, "1013", "Aisle E", "Row 4", 60),
    (1, "1014", "Aisle D", "Row 2", 40), (2, "1014", "Aisle D", "Row 3", 35), (3, "1014", "Aisle D", "Row 2", 30),
    (1, "1015", "Aisle H", "Row 3", 200),(2, "1015", "Aisle H", "Row 1", 180),(3, "1015", "Aisle H", "Row 2", 190),
    (1, "1016", "Aisle D", "Row 4", 25), (2, "1016", "Aisle D", "Row 3", 20), (3, "1016", "Aisle D", "Row 4", 18),
    (1, "1017", "Aisle E", "Row 5", 60), (2, "1017", "Aisle E", "Row 4", 55), (3, "1017", "Aisle E", "Row 5", 50),
    (1, "1018", "Aisle I", "Row 1", 70), (2, "1018", "Aisle I", "Row 2", 65), (3, "1018", "Aisle I", "Row 1", 60),
    (1, "1019", "Aisle J", "Row 1", 40), (2, "1019", "Aisle J", "Row 2", 35), (3, "1019", "Aisle J", "Row 1", 30),
    (1, "1020", "Aisle B", "Row 4", 90), (2, "1020", "Aisle B", "Row 5", 80), (3, "1020", "Aisle B", "Row 4", 75),
    (1, "1021", "Aisle A", "Row 5", 35), (2, "1021", "Aisle A", "Row 4", 30), (3, "1021", "Aisle A", "Row 5", 25),
    (1, "1022", "Aisle D", "Row 5", 20), (2, "1022", "Aisle D", "Row 4", 15), (3, "1022", "Aisle D", "Row 5", 18),
    (1, "1023", "Aisle B", "Row 5", 150),(2, "1023", "Aisle B", "Row 4", 130),(3, "1023", "Aisle B", "Row 5", 140),
    (1, "1024", "Aisle F", "Row 3", 45), (2, "1024", "Aisle F", "Row 4", 40), (3, "1024", "Aisle F", "Row 3", 35),
    (1, "1025", "Aisle E", "Row 6", 50), (2, "1025", "Aisle E", "Row 5", 45), (3, "1025", "Aisle E", "Row 6", 40),
]
cursor.executemany("INSERT OR IGNORE INTO inventory (store_id, barcode, aisle, row_number, stock) VALUES (?,?,?,?,?)", inventory)

conn.commit()
conn.close()
print("Database seeded successfully!")