from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# ---------------- DB ----------------
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  item TEXT,
                  quantity INTEGER)''')

    c.execute('''CREATE TABLE IF NOT EXISTS bookings
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  date TEXT,
                  time TEXT)''')

    c.execute('''CREATE TABLE IF NOT EXISTS contacts
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  message TEXT)''')

    conn.commit()
    conn.close()

init_db()

# ---------------- PAGES ----------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/menu')
def menu():
    return render_template('menu.html')

@app.route('/order')
def order():
    return render_template('order.html')

@app.route('/booking')
def booking():
    return render_template('booking.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# ---------------- API ----------------
@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("INSERT INTO orders (name, item, quantity) VALUES (?, ?, ?)",
              (data['name'], data['item'], data['quantity']))

    conn.commit()
    conn.close()

    return jsonify({"message": "Order placed successfully ✔"})

@app.route('/api/book', methods=['POST'])
def book():
    data = request.json

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("INSERT INTO bookings (name, date, time) VALUES (?, ?, ?)",
              (data['name'], data['date'], data['time']))

    conn.commit()
    conn.close()

    return jsonify({"message": "Booking successful ✔"})

@app.route('/api/contact', methods=['POST'])
def contact_form():
    data = request.json

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("INSERT INTO contacts (name, message) VALUES (?, ?)",
              (data['name'], data['message']))

    conn.commit()
    conn.close()

    return jsonify({"message": "Message sent ✔"})

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)