print("Finance Tracker Started")
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            category TEXT,
            amount REAL
        )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/")
def index():
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM transactions ORDER BY id DESC")
    transactions = cur.fetchall()

    cur.execute("SELECT SUM(amount) FROM transactions WHERE type='Income'")
    income = cur.fetchone()[0] or 0

    cur.execute("SELECT SUM(amount) FROM transactions WHERE type='Expense'")
    expense = cur.fetchone()[0] or 0

    balance = income - expense

    conn.close()

    return render_template(
        "index.html",
        transactions=transactions,
        income=income,
        expense=expense,
        balance=balance
    )


@app.route("/add", methods=["POST"])
def add():

    ttype = request.form["type"]
    category = request.form["category"]
    amount = float(request.form["amount"])

    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO transactions(type,category,amount) VALUES(?,?,?)",
        (ttype, category, amount)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)