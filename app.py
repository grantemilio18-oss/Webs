
from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Base de datos en la misma carpeta que app.py
db_path = os.path.join(os.path.dirname(__file__), 'usuarios.db')

# Crear base de datos y tabla si no existe
conn = sqlite3.connect(db_path)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
              nombre TEXT,
              email TEXT)''')
conn.commit()
conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("SELECT * FROM users")
    users = c.fetchall()
    conn.close()
    return render_template('index.html', users=users)

@app.route('/add', methods=['POST'])
def add_user():
    nombre = request.form['nombre']
    email = request.form['email']
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("INSERT INTO users (nombre, email) VALUES (?, ?)", (nombre, email))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)
