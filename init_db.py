import sqlite3

def init_db():
    connection = sqlite3.connect('library.db')
    cursor = connection.cursor()

    # Create books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available'
        )
    ''')

    # Insert sample data
    cursor.executemany('''
        INSERT INTO books (title, author, status) VALUES (?, ?, ?)
    ''', [
        ('The Great Gatsby', 'F. Scott Fitzgerald', 'Available'),
        ('1984', 'George Orwell', 'Available'),
        ('To Kill a Mockingbird', 'Harper Lee', 'Issued')
    ])

    connection.commit()
    connection.close()
    print("Database library.db initialized successfully.")

if __name__ == '__main__':
    init_db()
