from flask import Flask, render_template, request, redirect, url_for, session, make_response
import sqlite3
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

app = Flask(__name__)
app.secret_key = "supersecretkey"

# ---------------- DATABASE ----------------

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# ---------------- LOAD DATASET ----------------

DATA_FILE = "Behavioral_Disorders_TD-PCL_expanded.xlsx"

data = pd.read_excel(DATA_FILE)
data.fillna("", inplace=True)

symptom_col = "Symptoms"
disorder_col = "Disorder"

vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(data[symptom_col].astype(str))

# ---------------- ROUTES ----------------

@app.route('/')
def index():
    return render_template("index.html")

# ---------- AUTH ----------

@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        c = conn.cursor()

        try:
            c.execute("INSERT INTO users(username,password) VALUES (?,?)",(username,password))
            conn.commit()
        except:
            return "Username already exists"

        conn.close()
        return redirect(url_for('index'))

    return render_template("signup.html")


@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))
    user = c.fetchone()
    conn.close()

    if user:
        session['username'] = username
        return redirect(url_for('home'))
    else:
        return "Invalid username or password"


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# ---------- HOME ----------

@app.route('/home')
def home():
    if 'username' not in session:
        return redirect(url_for('index'))
    return render_template("home.html")

# ---------- DIAGNOSIS ----------

@app.route('/diagnosis', methods=['GET','POST'])
def diagnosis():
    if request.method == 'POST':

        name = request.form.get("name")
        symptoms = request.form.get("symptoms")

        if not symptoms:
            return render_template("diagnosis.html", error="Please enter symptoms")

        user_vec = vectorizer.transform([symptoms])
        sim = cosine_similarity(user_vec, tfidf_matrix)

        max_score = sim.max()

        if max_score < 0.2:
            disorder = "No matching disorder found"
        else:
            disorder = str(data.iloc[sim.argmax()][disorder_col])

        precaution = "Please consult a qualified medical professional for confirmation."

        session['patient'] = name
        session['disease'] = disorder
        session['precaution'] = precaution

        return render_template(
            "result.html",
            patient=name,
            disease_name=disorder,
            precautions=precaution
        )

    return render_template("diagnosis.html")

# ---------- PDF ----------

@app.route('/download_pdf')
def download_pdf():

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)

    p.setFont("Helvetica-Bold",16)
    p.drawString(50,750,"Medicine Diagnosis Report")

    p.setFont("Helvetica",12)
    p.drawString(50,720,f"Patient: {session.get('patient','')}")
    p.drawString(50,690,f"Disorder: {session.get('disease','')}")

    text = p.beginText(50,650)
    text.textLine("Precautions:")
    text.textLine(session.get('precaution',''))
    p.drawText(text)

    p.showPage()
    p.save()

    buffer.seek(0)

    response = make_response(buffer.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'attachment; filename=diagnosis_report.pdf'

    return response

# ---------- STATIC PAGES ----------

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact', methods=['GET','POST'])
def contact():
    if request.method == 'POST':
        return render_template("contact.html", success=True)
    return render_template("contact.html")

# ---------------- MAIN ----------------

if __name__ == "__main__":
    app.run(debug=True)
