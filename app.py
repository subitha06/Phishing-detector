from flask import Flask, render_template, request, redirect, session, jsonify, send_file
import sqlite3, pickle
from feature_extraction import extract_features
from docx import Document

app = Flask(__name__)
app.secret_key = "secret123"

model = pickle.load(open("model.pkl", "rb"))

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conn.commit()
    conn.close()
init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return redirect("/login")

# ---------- LOGIN ----------
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (u,p))

        if c.fetchone():
            session["user"] = u
            return redirect("/url")

        return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# ---------- PAGES ----------
@app.route("/url")
def url_page():
    return render_template("url_page.html")

@app.route("/file")
def file_page():
    return render_template("file_page.html")

@app.route("/password")
def password_page():
    return render_template("password_page.html")

# ---------- HELPERS ----------
def highlight(text):
    risky = ["login","password","bank","verify","account","secure","update"]
    for w in risky:
        text = text.replace(w, f"<span style='color:red;font-weight:bold'>{w}</span>")
    return text

def threat_level(score):
    if score < 30: return "LOW"
    elif score < 70: return "MEDIUM"
    else: return "HIGH"

# ---------- PASSWORD CHECK ----------
def check_password_strength(password):

    score = 0
    tips = []

    if len(password) >= 8:
        score += 20
    else:
        tips.append("Use at least 8 characters")

    if any(c.islower() for c in password):
        score += 20
    else:
        tips.append("Add lowercase letters")

    if any(c.isupper() for c in password):
        score += 20
    else:
        tips.append("Add uppercase letters")

    if any(c.isdigit() for c in password):
        score += 20
    else:
        tips.append("Include numbers")

    if any(c in "!@#$%^&*" for c in password):
        score += 20
    else:
        tips.append("Use special characters")

    if score < 40:
        level = "WEAK"
    elif score < 80:
        level = "MEDIUM"
    else:
        level = "STRONG"

    report = f"""
<b>Password Strength:</b> {level}<br><br>
Score: {score}/100<br><br>

Recommendations:<br>
"""

    for t in tips:
        report += f"- {t}<br>"

    return score, level, report

# ---------- URL ANALYSIS ----------
def analyze_url(url):

    f = [extract_features(url)]
    pred = model.predict(f)[0]
    prob = model.predict_proba(f)[0][1]

    score = round(prob * 100, 2)
    level = threat_level(score)
    result = "PHISHING" if pred == 1 else "SAFE"

    report = f"""
<b>Threat Level:</b> {level}<br><br>
This URL is classified as <b>{result}</b> with risk {score}%.
Avoid entering sensitive data on suspicious sites.
"""
    report = highlight(report)

    short = f"Threat: {level}. URL is {result}. Risk {score}%."

    return result, score, level, report, short

# ---------- FILE ANALYSIS ----------
def analyze_file(content):

    text = content.lower()
    risky_words = ["login","password","bank","verify","account"]

    risk = sum(w in text for w in risky_words)
    score = min(risk * 20, 100)
    level = threat_level(score)

    result = "SUSPICIOUS" if risk > 1 else "SAFE"

    report = f"""
<b>Threat Level:</b> {level}<br><br>
This file is <b>{result}</b>.
Avoid sharing sensitive content.
"""
    report = highlight(report)

    short = f"Threat: {level}. File is {result}."

    return result, report, short

# ---------- ROUTES ----------
@app.route("/scan_url", methods=["POST"])
def scan_url():
    url = request.form["url"]
    r,s,l,rep,short = analyze_url(url)

    return jsonify({"result":r,"score":s,"level":l,"report":rep,"short":short})

@app.route("/scan_file", methods=["POST"])
def scan_file():
    file = request.files["file"]
    content = file.read().decode("utf-8", errors="ignore")

    r,rep,short = analyze_file(content)

    return jsonify({"result":r,"report":rep,"short":short})

# ---------- PASSWORD ROUTE ----------
@app.route("/check_password", methods=["POST"])
def check_password():

    password = request.form["password"]

    score, level, report = check_password_strength(password)

    return jsonify({
        "score": score,
        "level": level,
        "report": report
    })

# ---------- DOWNLOAD ----------
@app.route("/download", methods=["POST"])
def download():
    data = request.get_json()

    doc = Document()
    doc.add_heading("SECURITY REPORT", 0)

    for d in data:
        doc.add_paragraph(d["short"])

    path = "report.docx"
    doc.save(path)

    return send_file(path, as_attachment=True)

# ---------- EXTENSION ----------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        url = data.get("url")

        f = [extract_features(url)]
        pred = model.predict(f)[0]
        prob = model.predict_proba(f)[0][1]

        score = round(prob * 100, 2)
        result = "Phishing" if pred == 1 else "Safe"

        return jsonify({"result":result,"score":score})

    except:
        return jsonify({"result":"Safe","score":0})

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)