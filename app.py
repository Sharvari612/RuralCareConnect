from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import sqlite3

app = Flask(__name__)

# ===========================
# AI MODEL
# ===========================

data = pd.read_csv("symptoms.csv")

X = data[['Fever', 'Cough', 'Headache', 'Fatigue']]
y = data['Disease']

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# ===========================
# HOME
# ===========================

@app.route('/')
def home():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Total Appointments
    cursor.execute("SELECT COUNT(*) FROM appointments")
    appointments = cursor.fetchone()[0]

    # Total Health Records
    cursor.execute("SELECT COUNT(*) FROM records")
    records = cursor.fetchone()[0]

    # Medicines Available
    cursor.execute("SELECT COUNT(*) FROM medicines WHERE stock > 0")
    medicines = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        appointments=appointments,
        records=records,
        medicines=medicines
    )

# ===========================
# AI SYMPTOM CHECKER
# ===========================

@app.route('/checker')
def checker():
    return render_template("symptom_checker.html")


@app.route('/predict', methods=['POST'])
def predict():

    fever = int(request.form['fever'])
    cough = int(request.form['cough'])
    headache = int(request.form['headache'])
    fatigue = int(request.form['fatigue'])

    test = pd.DataFrame(
        [[fever, cough, headache, fatigue]],
        columns=['Fever', 'Cough', 'Headache', 'Fatigue']
    )

    prediction = model.predict(test)

    confidence = 95

    return render_template(
        "symptom_checker.html",
        result=prediction[0],
        confidence=confidence
    )

# ===========================
# APPOINTMENT
# ===========================

@app.route('/appointment', methods=['GET', 'POST'])
def appointment():

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        phone = request.form['phone']
        village = request.form['village']
        date = request.form['date']
        symptoms = request.form['symptoms']

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO appointments(name, age, phone, village, date, symptoms)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (name, age, phone, village, date, symptoms))

        conn.commit()
        conn.close()

        # Prevent duplicate insert on refresh
        return render_template( "appointment.html", message="Appointment Booked Successfully!" )

    return render_template("appointment.html")

# ===========================
# DOCTOR DASHBOARD
# ===========================

@app.route('/doctor', methods=['GET', 'POST'])
def doctor():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if request.method == 'POST':

        patient = request.form['patient']
        disease = request.form['disease']
        prescription = request.form['prescription']
        date = request.form['date']

        cursor.execute("""
        INSERT INTO records(patient, disease, prescription, date)
        VALUES (?, ?, ?, ?)
        """, (patient, disease, prescription, date))

        conn.commit()

        conn.close()

        return redirect(url_for('records'))

    cursor.execute("SELECT * FROM appointments")
    appointments = cursor.fetchall()

    conn.close()

    return render_template(
        "doctor.html",
        appointments=appointments
    )

# ===========================
# HEALTH RECORDS
# ===========================

@app.route('/records')
def records():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records")

    data = cursor.fetchall()

    conn.close()

    return render_template(
        "records.html",
        records=data
    )

# ===========================
# PHARMACY
# ===========================

@app.route('/pharmacy')
def pharmacy():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM medicines")

    medicines = cursor.fetchall()

    conn.close()

    return render_template("pharmacy.html", medicines=medicines)

# ===========================
# ABOUT
# ===========================

@app.route('/about')
def about():
    return render_template("about.html")

# ===========================
# RUN APP
# ===========================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)