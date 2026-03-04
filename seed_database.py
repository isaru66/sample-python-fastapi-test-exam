"""Seed the SQLite database with mock product data."""

import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), "products.db")

PRODUCTS = [
    # Electronics
    ("Wireless Mouse", "Ergonomic wireless mouse with USB receiver", 29.99, "Electronics"),
    ("Mechanical Keyboard", "RGB mechanical keyboard with blue switches", 89.99, "Electronics"),
    ("USB-C Hub", "7-in-1 USB-C hub with HDMI and ethernet", 45.50, "Electronics"),
    ("Webcam HD", "1080p webcam with built-in microphone", 64.99, "Electronics"),
    # Clothing
    ("Cotton T-Shirt", "100% cotton crew neck t-shirt", 19.99, "Clothing"),
    ("Denim Jeans", "Classic fit denim jeans", 49.99, "Clothing"),
    ("Running Shoes", "Lightweight running shoes with cushioned sole", 79.99, "Clothing"),
    ("Winter Jacket", "Insulated waterproof winter jacket", 129.99, "Clothing"),
    # Food
    ("Organic Coffee Beans", "1kg bag of organic arabica coffee beans", 24.99, "Food"),
    ("Dark Chocolate Bar", "85% cacao dark chocolate bar", 4.99, "Food"),
    ("Olive Oil", "Extra virgin olive oil 500ml", 12.50, "Food"),
    ("Honey Jar", "Raw wildflower honey 350g", 8.99, "Food"),
    # Books
    ("Python Cookbook", "Recipes for mastering Python 3", 39.99, "Books"),
    ("Clean Code", "A handbook of agile software craftsmanship", 34.99, "Books"),
    ("Design Patterns", "Elements of reusable object-oriented software", 44.99, "Books"),
    ("The Pragmatic Programmer", "Your journey to mastery", 42.99, "Books"),
    # Sports
    ("Yoga Mat", "Non-slip exercise yoga mat 6mm", 25.99, "Sports"),
    ("Resistance Bands", "Set of 5 resistance bands with handles", 18.99, "Sports"),
    ("Water Bottle", "Insulated stainless steel water bottle 750ml", 15.99, "Sports"),
    ("Jump Rope", "Adjustable speed jump rope for cardio", 9.99, "Sports"),
]


def seed():
    """Create products table and insert mock data."""
    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            cost REAL NOT NULL,
            category TEXT NOT NULL
        )
    """)

    cursor.executemany(
        "INSERT INTO products (name, description, cost, category) VALUES (?, ?, ?, ?)",
        PRODUCTS,
    )

    conn.commit()
    conn.close()
    print(f"Database seeded with {len(PRODUCTS)} products at {DATABASE_PATH}")


if __name__ == "__main__":
    seed()
