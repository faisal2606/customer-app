
import mysql.connector
import time

for i in range(10):
    try:
        db = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="customerdb"
        )
        print("Connected to DB ✅")
        break
    except Exception as e:
        print("Waiting for DB...", e)
        time.sleep(5)

from flask import Flask, render_template, request
import mysql.connector
import os

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="db",
    user="root",
    password="root",
    database="customerdb"
)

cursor = db.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20)
)
""")

@app.route('/')
def form():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']

    cursor.execute(
        "INSERT INTO customers (name, email, phone) VALUES (%s, %s, %s)",
        (name, email, phone)
    )
    db.commit()

    return f"Saved: {name}, {email}, {phone}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

