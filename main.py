import sqlite3

# 1. Ma'lumotlar bazasiga ulanish (fayl yaratiladi)
connection = sqlite3.connect("relational_shop.db")
cursor = connection.cursor()

# 2. Jadvallarni yaratish (Relatsion model asosida)

# Kategoriyalar jadvali (Asosiy jadval)
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT, -- Asosiy kalit (Primary Key)
        category_name TEXT NOT NULL                    -- Atribut (Ustun)
    )
"""
)

# Mahsulotlar jadvali (Bog'langan jadval)
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Asosiy kalit
        product_name TEXT NOT NULL,                    -- Atribut
        price REAL CHECK(price > 0),                   -- Domen cheklovi (0 dan katta bo'lishi shart)
        category_id INTEGER,                           -- Tashqi kalit uchun ustun
        FOREIGN KEY (category_id) REFERENCES categories(category_id) -- Tashqi kalit (Foreign Key)
    )
"""
)

# 3. Ma'lumotlar qo'shish (Kortejlar)

# Kategoriyalar qo'shish
cursor.execute("INSERT INTO categories (category_name) VALUES ('Elektronika');")
cursor.execute("INSERT INTO categories (category_name) VALUES (' Kiyim-kechak');")

# Mahsulotlar qo'shish (Tashqi kalit orqali bog'lanish)
cursor.execute(
    "INSERT INTO products (product_name, price, category_id) VALUES ('Smartfon', 350.0, 1);"
)
cursor.execute(
    "INSERT INTO products (product_name, price, category_id) VALUES ('Noutbuk', 800.0, 1);"
)
cursor.execute(
    "INSERT INTO products (product_name, price, category_id) VALUES ('Kurtka', 45.0, 2);"
)

# O'zgarishlarni saqlash
connection.commit()

# 4. Ma'lumotlarni bog'lagan holda chiqarish (JOIN so'rovi)
cursor.execute(
    """
    SELECT p.product_name, p.price, c.category_name 
    FROM products p
    JOIN categories c ON p.category_id = c.category_id;
"""
)

rows = cursor.fetchall()
print("--- MAHSULOTLAR VA ULarning KATEGORIYALARI ---")
for row in rows:
    print(f"Mahsulot: {row[0]} | Narxi: ${row[1]} | Kategoriya: {row[2]}")

# Ulanishni yopish
connection.close()
