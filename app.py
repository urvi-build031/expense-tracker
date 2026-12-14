import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DB = "expense.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    with open("schema.sql") as f:
        conn.executescript(f.read())
    count = conn.execute("SELECT COUNT(*) FROM categories").fetchone()[0]
    if count == 0:
        for c in ["Food", "Travel", "Rent", "Shopping", "Salary", "Other"]:
            conn.execute("INSERT INTO categories (name) VALUES (?)", (c,))
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = get_db()
    rows = conn.execute("""
        SELECT t.id, t.type, t.amount, t.note, t.date, c.name AS category
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        ORDER BY t.date DESC, t.id DESC
    """).fetchall()
    income = conn.execute(
        "SELECT COALESCE(SUM(amount),0) FROM transactions WHERE type='income'"
    ).fetchone()[0]
    expense = conn.execute(
        "SELECT COALESCE(SUM(amount),0) FROM transactions WHERE type='expense'"
    ).fetchone()[0]
    conn.close()
    return render_template("index.html", rows=rows, income=income,
                           expense=expense, balance=income - expense)

@app.route("/add", methods=["GET", "POST"])
def add():
    conn = get_db()
    if request.method == "POST":
        conn.execute(
            "INSERT INTO transactions (type, amount, category_id, note, date) VALUES (?,?,?,?,?)",
            (request.form["type"], float(request.form["amount"]),
             request.form["category_id"], request.form["note"], request.form["date"]))
        conn.commit()
        conn.close()
        return redirect("/")
    cats = conn.execute("SELECT * FROM categories").fetchall()
    conn.close()
    return render_template("add.html", cats=cats)

@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM transactions WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/report")
def report():
    conn = get_db()
    data = conn.execute("""
        SELECT strftime('%Y-%m', date) AS month, type, SUM(amount) AS total
        FROM transactions
        GROUP BY month, type
        ORDER BY month DESC
    """).fetchall()
    conn.close()
    return render_template("report.html", data=data)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)