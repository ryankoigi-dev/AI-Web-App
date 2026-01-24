from flask import Flask, render_template, request
import sqlite3
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def get_db():
    return sqlite3.connect("records.db")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        text = request.form["text"]
        X = vectorizer.transform([text])
        prediction = model.predict(X)[0]

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO records (content, category) VALUES (?,?)",
            (text, prediction)
        )
        db.commit()
        db.close()

    return render_template("index.html", prediction=prediction)

@app.route("/dashboard")
def dashboard():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM records")
    records = cur.fetchall()
    db.close()
    return render_template("dashboard.html", records=records)

if __name__ == "__main__":
    app.run(debug=True)
