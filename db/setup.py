import sqlite3
from config import DB_PATH


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            stock INTEGER
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY,
            product_id INTEGER,
            quantity INTEGER,
            status TEXT,
            created_at TEXT
        )
    """)

    # seed only if empty
    if c.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
        products = [
            (1, "Wireless Mouse", "Electronics", 29.99, 150),
            (2, "Mechanical Keyboard", "Electronics", 89.99, 75),
            (3, "USB-C Hub", "Electronics", 49.99, 200),
            (4, "Standing Desk Mat", "Office", 39.99, 90),
            (5, "Monitor Stand", "Office", 59.99, 60),
            (6, "Webcam HD 1080p", "Electronics", 79.99, 45),
            (7, "Noise Cancelling Headphones", "Electronics", 149.99, 30),
            (8, "Ergonomic Chair Cushion", "Office", 34.99, 120),
            (9, "LED Desk Lamp", "Office", 44.99, 85),
            (10, "Portable SSD 1TB", "Electronics", 119.99, 55),
        ]
        c.executemany("INSERT INTO products VALUES (?, ?, ?, ?, ?)", products)

    if c.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 0:
        orders = [
            (1, 1, 2, "delivered", "2024-01-05"),
            (2, 3, 1, "delivered", "2024-01-08"),
            (3, 7, 1, "shipped", "2024-01-12"),
            (4, 2, 1, "processing", "2024-01-15"),
            (5, 5, 3, "delivered", "2024-01-18"),
            (6, 10, 1, "shipped", "2024-01-20"),
            (7, 4, 2, "delivered", "2024-01-22"),
            (8, 6, 1, "processing", "2024-01-25"),
            (9, 9, 2, "delivered", "2024-01-27"),
            (10, 8, 4, "cancelled", "2024-01-30"),
        ]
        c.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders)

    conn.commit()
    conn.close()


def get_schema():
    # schema string so the LLM knows what tables exist
    return """
Tables:
- products(id, name, category, price, stock)
- orders(id, product_id, quantity, status, created_at)

products.id = orders.product_id
""".strip()


def run_query(sql: str) -> str:
    sql = sql.strip()
    if not sql.upper().startswith("SELECT"):
        return "Error: only SELECT queries allowed"

    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(sql)
        rows = c.fetchall()
        cols = [d[0] for d in c.description]
        conn.close()

        if not rows:
            return "No results found."

        # format as simple table
        lines = [" | ".join(cols)]
        lines.append("-" * len(lines[0]))
        for row in rows:
            lines.append(" | ".join(str(v) for v in row))
        return "\n".join(lines)
    except Exception as e:
        return f"Query error: {e}"
