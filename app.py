from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Intentionally Vulnerable (for audit)
app.secret_key = "admin123"


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Intentionally vulnerable SQL Injection
    query = f"""
    SELECT * FROM users
    WHERE username='{username}'
    AND password='{password}'
    """

    result = cursor.execute(query).fetchone()

    conn.close()

    if result:
        return render_template(
            "dashboard.html",
            username=username
        )
    else:
        return """
        <h2 style='color:red;text-align:center'>
        Invalid Username or Password
        </h2>
        <center><a href='/'>Try Again</a></center>
        """


if __name__ == "__main__":
    app.run(debug=True)
    