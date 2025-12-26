import sqlite3

def create_connection():
    conn = sqlite3.connect("library.db")
    return conn

def setup_database():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS borrowed_books (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT NOT NULL,
                        book_title TEXT NOT NULL,
                        due_date TEXT NOT NULL
                    )''')
    conn.commit()
    conn.close()

def add_borrower(name, email, book_title, due_date):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO borrowed_books (name, email, book_title, due_date) VALUES (?, ?, ?, ?)",
                   (name, email, book_title, due_date))
    conn.commit()
    conn.close()

def get_borrowed_books():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM borrowed_books")
    rows = cursor.fetchall()
    conn.close()
    return rows
