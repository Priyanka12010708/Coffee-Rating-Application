from flask import Flask, render_template, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB = Path(__file__).with_name("coffee.db")

COFFEES = [
    ("Ethiopian Yirgacheffe", "A bright and fruity coffee with floral notes.", "☕"),
    ("Sumatra Mandheling", "A rich, earthy coffee with a smooth finish.", "🫘"),
    ("Cold Brew Nitro", "A smooth and refreshing chilled coffee.", "🥤"),
    ("Vanilla Latte", "Espresso blended with milk and vanilla.", "🍵"),
    ("Mexican Chiapas", "A balanced coffee with chocolate notes.", "☕"),
    ("Classic Cappuccino", "Espresso topped with steamed milk foam.", "🥛"),
    ("Caramel Macchiato", "A delicious coffee with caramel flavour.", "🧋"),
    ("Mocha Coffee", "A tasty combination of coffee and chocolate.", "🍫")
]

def connect_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_db():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS coffees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT NOT NULL,
                emoji TEXT NOT NULL,
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)
        conn.executemany("""
            INSERT OR IGNORE INTO coffees (name, description, emoji)
            VALUES (?, ?, ?)
        """, COFFEES)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/coffees", methods=["GET"])
def get_coffees():
    with connect_db() as conn:
        coffees = conn.execute(
            "SELECT * FROM coffees ORDER BY id"
        ).fetchall()
    return jsonify([dict(coffee) for coffee in coffees])

@app.route("/api/coffees/<int:coffee_id>/vote", methods=["POST"])
def vote(coffee_id):
    with connect_db() as conn:
        cursor = conn.execute(
            "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
            (coffee_id,)
        )
        if cursor.rowcount == 0:
            return jsonify({"error": "Coffee item not found"}), 404
        coffee = conn.execute(
            "SELECT * FROM coffees WHERE id = ?",
            (coffee_id,)
        ).fetchone()
    return jsonify({
        "success": True,
        "message": "Your vote has been recorded!",
        "coffee": dict(coffee)
    })

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "running", "database": "connected"})

initialize_db()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
