from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Add transaction
@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    if request.method == "POST":
        user_id = request.form["user_id"]
        category_id = request.form["category_id"]
        amount = request.form["amount"]
        transaction_type = request.form["type"]
        date = request.form["date"]

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO transactions
            (user_id, category_id, amount, transaction_type, transaction_date)
            VALUES (%s, %s, %s, %s, %s)
        """, (user_id, category_id, amount, transaction_type, date))

        conn.commit()
        cur.close()
        conn.close()

        return redirect("/view")

    return render_template("add_transaction.html")


# View transactions
@app.route("/view")
def view_transactions():
    conn = get_connection()
    cur = conn.cursor()

    # All transactions
    cur.execute("SELECT * FROM transactions ORDER BY transaction_date DESC")
    transactions = cur.fetchall()

    # Summary
    cur.execute("""
        SELECT transaction_type, SUM(amount)
        FROM transactions
        GROUP BY transaction_type
    """)
    summary = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "view_transactions.html",
        transactions=transactions,
        summary=summary
    )


if __name__ == "__main__":
    app.run(debug=True)
