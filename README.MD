# 🏥 Hospital Patient Feedback & Survey Management System

A web-based hospital feedback system built with **Flask** and **MongoDB**, allowing patients to submit department-wise feedback and admins to view all responses on a dashboard.

---

## 📁 Project Structure

```
hospital-feedback-system/
│
├── app.py                  # Main Flask application
│
├── templates/              # HTML pages (Jinja2 templates)
│   ├── login.html          # Login page for patients and admin
│   ├── survey.html         # Patient feedback form
│   └── admin.html          # Admin dashboard
│
├── static/                 # Static assets
│   └── css/
│       └── style.css       # Stylesheet
│
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## ⚙️ Tech Stack

| Layer      | Technology        |
|------------|-------------------|
| Backend    | Python, Flask     |
| Database   | MongoDB (PyMongo) |
| Frontend   | HTML, CSS         |
| Server     | Flask Dev Server  |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- MongoDB 8.x installed locally
- pip

---

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/hospital-feedback-system.git
cd hospital-feedback-system
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start MongoDB

**Windows:**
```powershell
net start MongoDB
```

> If MongoDB is not installed as a service, run it manually:
> ```powershell
> & "C:\Program Files\MongoDB\Server\8.2\bin\mongod.exe" --dbpath "C:\data\db"
> ```

**Linux/macOS:**
```bash
sudo systemctl start mongod
```

### 4. Run the App

```bash
python app.py
```

Open your browser and go to: **http://localhost:5000**

---

## 🔐 Login Credentials (Demo)

| Role    | Email                  | Password |
|---------|------------------------|----------|
| Patient | patient@test.com       | 123      |
| Admin   | admin@hospital.com     | admin    |

> ⚠️ These are hardcoded mock users for demo/academic purposes. In production, use a proper users collection in MongoDB with hashed passwords.

---

## 🖥️ Features

- 🔐 Role-based login (Patient / Admin)
- 📝 Department-wise patient feedback form
- ⭐ Star rating system
- 📊 Admin dashboard showing all submitted feedback
- 🗄️ MongoDB integration for persistent data storage
- 🔒 Session management with Flask

---

## 📦 requirements.txt

```
flask
pymongo
```

Generate it yourself with:
```bash
pip freeze > requirements.txt
```

---

## 📸 Screenshots

> Add screenshots of your login page, survey form, and admin dashboard here.

---

## 🎓 Academic Context

This project was developed as part of an **Advanced Database Management Systems (ADBMS)** Problem-Based Learning (PBL) assignment.

---

## 📄 License

This project is for educational purposes only.
