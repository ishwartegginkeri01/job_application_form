from flask import Flask, request, render_template
import psycopg2

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit_form():
    name = request.form.get("fullname")
    email = request.form.get("email")
    phone = request.form.get("phone")
    position = request.form.get("position")

    try:
        conn = psycopg2.connect(
            host="localhost",
            database="jobdb",
            user="postgres",
            password="pass123"
        )
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO applications (name, email, phone, position) VALUES (%s, %s, %s, %s)",
            (name, email, phone, position)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return "Form submitted successfully!"

    except Exception as e:
        return f"Error: {e}", 500


if __name__ == "__main__":
    app.run(debug=True)