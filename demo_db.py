import sqlite3

def create_demo_database():
    # 1. Connect to the database
    # If the file doesn't exist, it will be created automatically.
    conn = sqlite3.connect('my_data.db')
    cursor = conn.cursor()

    # 2. Create a Table
    # We'll drop it first if it exists so you can run this script multiple times safely.
    cursor.execute('DROP TABLE IF EXISTS products')
    
    create_table_query = '''
    CREATE TABLE products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT,
        price REAL,
        stock_quantity INTEGER
    );
    '''
    cursor.execute(create_table_query)

    # 3. Insert Dummy Data
    sample_data = [
        (1, 'Laptop Pro', 'Electronics', 1200.00, 15),
        (2, 'Wireless Mouse', 'Electronics', 25.50, 100),
        (3, 'Office Chair', 'Furniture', 150.00, 10),
        (4, 'Desk Lamp', 'Furniture', 45.00, 30),
        (5, 'Gaming Monitor', 'Electronics', 350.00, 8),
        (6, 'Coffee Mug', 'Kitchen', 12.99, 50),
        (7, 'Mechanical Keyboard', 'Electronics', 85.00, 25)
    ]

    cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?, ?)', sample_data)

    # 4. Commit changes and verify
    conn.commit()
    print("Database 'demo_store.db' created successfully.")
    
    # Optional: Print out the data to prove it worked
    print("\nCurrent Data in DB:")
    for row in cursor.execute('SELECT * FROM products'):
        print(row)

    conn.close()

if __name__ == "__main__":
    create_demo_database()