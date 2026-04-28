from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
# Secure secret key for flash messages
app.secret_key = os.urandom(24)

def get_db_connection():
    conn = sqlite3.connect('library.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM books ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', books=books)

@app.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']

        if title and author:
            conn = get_db_connection()
            conn.execute('INSERT INTO books (title, author) VALUES (?, ?)', (title, author))
            conn.commit()
            conn.close()
            flash('Book added successfully!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Title and Author are required!', 'danger')

    return redirect(url_for('index'))

@app.route('/issue/<int:id>', methods=('POST',))
def issue(id):
    conn = get_db_connection()
    conn.execute('UPDATE books SET status = "Issued" WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Book issued successfully!', 'warning')
    return redirect(url_for('index'))

@app.route('/return/<int:id>', methods=('POST',))
def return_book(id):
    conn = get_db_connection()
    conn.execute('UPDATE books SET status = "Available" WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Book returned successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/health')
def health():
    return 'OK', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

