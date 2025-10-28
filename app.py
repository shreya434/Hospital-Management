from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('hospital.db')
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS Doctor(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    specialization TEXT NOT NULL
                )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS Patient(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER,
                    disease TEXT
                )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS Medicine(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    quantity INTEGER
                )''')
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/doctor', methods=['GET', 'POST'])
def doctor():
    conn = sqlite3.connect('hospital.db')
    cur = conn.cursor()
    if request.method == 'POST':
        name = request.form['name']
        specialization = request.form['specialization']
        cur.execute("INSERT INTO Doctor (name, specialization) VALUES (?, ?)", (name, specialization))
        conn.commit()
        return redirect('/doctor')
    cur.execute("SELECT * FROM Doctor")
    doctors = cur.fetchall()
    conn.close()
    return render_template('doctor.html', doctors=doctors)

@app.route('/patient', methods=['GET', 'POST'])
def patient():
    conn = sqlite3.connect('hospital.db')
    cur = conn.cursor()
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        disease = request.form['disease']
        cur.execute("INSERT INTO Patient (name, age, disease) VALUES (?, ?, ?)", (name, age, disease))
        conn.commit()
        return redirect('/patient')
    cur.execute("SELECT * FROM Patient")
    patients = cur.fetchall()
    conn.close()
    return render_template('patient.html', patients=patients)

@app.route('/medicine', methods=['GET', 'POST'])
def medicine():
    conn = sqlite3.connect('hospital.db')
    cur = conn.cursor()
    if request.method == 'POST':
        name = request.form['name']
        quantity = request.form['quantity']
        cur.execute("INSERT INTO Medicine (name, quantity) VALUES (?, ?)", (name, quantity))
        conn.commit()
        return redirect('/medicine')
    cur.execute("SELECT * FROM Medicine")
    medicines = cur.fetchall()
    conn.close()
    return render_template('medicine.html', medicines=medicines)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
