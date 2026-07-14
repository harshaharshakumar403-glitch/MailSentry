from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/emails")
def emails():
    df = pd.read_csv("output/emails.csv")
    emails = df.to_dict(orient="records")
    return render_template("emails.html", emails=emails)

@app.route("/analytics")
def analytics():
    return render_template("analytics.html")

if __name__ == "__main__":
    app.run(debug=True)