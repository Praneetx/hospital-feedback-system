from flask import Flask, render_template, request, redirect, url_for, session, flash
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)
app.secret_key = "hospital_secure_key_99"
# MongoDB Setup
client = MongoClient("mongodb://localhost:27017/")
db = client.hospital_db
feedbacks_col = db.feedbacks

# Mock Users (In a real app, store these in a 'users' collection in MongoDB)
USERS = {
    "patient@test.com": {"password": "123", "role": "patient", "name": "Praneet"},
    "admin@hospital.com": {"password": "admin", "role": "admin", "name": "Chief Admin"}
}

@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/auth', methods=['POST'])
def auth():
    email = request.form.get('email')
    password = request.form.get('password')
    
    user = USERS.get(email)
    if user and user['password'] == password:
        session['user'] = email
        session['role'] = user['role']
        session['name'] = user['name']
        
        if user['role'] == 'admin':
            return redirect(url_for('admin_dashboard'))
        return redirect(url_for('patient_survey'))
    
    return "Invalid Credentials. <a href='/'>Try again</a>"

@app.route('/survey')
def patient_survey():
    if 'user' not in session or session['role'] != 'patient':
        return redirect(url_for('login_page'))
    return render_template('survey.html', name=session['name'])

@app.route('/submit_feedback', methods=['POST'])
def submit():
    data = {
        "patient_email": session.get('user'),
        "patient_name": session.get('name'),
        "dept": request.form.get("dept"),
        "rating": int(request.form.get("rating")),
        "comment": request.form.get("comment"),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    feedbacks_col.insert_one(data)
    return "<h3>Success! Feedback submitted.</h3><a href='/logout'>Logout</a>"

@app.route('/admin')
def admin_dashboard():
    if 'user' not in session or session['role'] != 'admin':
        return "Unauthorized Access!", 403
    
    feedbacks = list(feedbacks_col.find().sort("date", -1))
    return render_template('admin.html', feedbacks=feedbacks, name=session['name'])

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login_page'))

if __name__ == '__main__':
    app.run(debug=True)