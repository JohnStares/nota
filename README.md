# 📝 Nota — A Simple Notes App

A beginner-friendly notes application built with **Python Flask**. This project is used as a teaching tool to help students understand how backend web development works — from routing and templating to user authentication and database interaction.

---

## 🎯 Purpose

This is a tutorial project designed for beginner students stepping into backend development for the first time. It is intentionally kept simple so that core concepts are easy to follow and understand without getting lost in complexity.

---

## 🧠 What Students Learn

- Setting up a Flask application and blueprints
- Creating and rendering Jinja2 HTML templates
- Handling GET and POST HTTP requests
- User authentication — sign up, sign in, and logout
- Protecting routes with sessions and Flask-Login
- Basic CRUD operations (Create, Read, Update, Delete)
- Connecting Flask to a database with Flask-SQLAlchemy

---

## 📄 Pages

| Page | Description |
|------|-------------|
| **Sign Up** | Register with first name, last name, email and password |
| **Sign In** | Log in with email and password |
| **Home** | View all your notes, add new ones, and delete any |
| **Edit** | Update an existing note |

---

## 🛠 Tech Stack

- **Python 3** + **Flask**
- **Flask-SQLAlchemy** — database ORM
- **Flask-Login** — session management
- **Flask-WTF** — CSRF protection
- **Jinja2** — HTML templating
- **HTML & CSS** — frontend (no JavaScript frameworks)

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/your-username/nota.git
cd nota

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
flask run
```

Then open your browser and visit `http://127.0.0.1:5000`

---

## 📁 Project Structure

```
nota/
├── main.py/  # App factory, All routes / views, Database models (User, Note)
├── templates/
│   ├── signup.html
│   ├── signin.html
│   ├── home.html
│   └── edit.html
├── static/
│   └── styles.css
└── requirements.txt
```

---

## 👨‍🏫 A Note to Students

If this is your first time building a web app — welcome! Don't worry if everything doesn't click immediately. Go through each file one at a time, read the comments, and trace how a request travels from the browser → Flask route → database → back to the browser as an HTML page. That cycle is the heart of backend development.

---

*Built for educational purposes.*