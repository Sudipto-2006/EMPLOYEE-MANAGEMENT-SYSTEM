# 🏢 Employee Management System (HR System)

A lightweight, decoupled full-stack web application for managing employee records. This project features a **RESTful API backend** built with Flask and SQLAlchemy, and a clean, interactive **frontend dashboard** built with Streamlit and Pandas.

## ✨ Features

* **Create:** Add new employees to the system with their name, department, role, and salary.
* **Read:** View a complete roster of all employees in a clean, tabular format.
* **Update:** Modify existing employee details instantly.
* **Delete:** Remove employee records from the database.
* **Decoupled Architecture:** The frontend and backend run independently, making it highly scalable. 
* **Lightweight Database:** Uses SQLite for easy setup and local development.

## 🛠️ Tech Stack

* **Backend:** Python, Flask, Flask-SQLAlchemy
* **Frontend:** Python, Streamlit, Pandas, Requests
* **Database:** SQLite
* **Environment:** macOS / Linux / Windows compatible

## 📂 Project Structure

```text
hr_system/
│
├── app.py              # The Flask Backend API
├── frontend.py         # The Streamlit Frontend UI
├── employees.db        # SQLite Database (Auto-generated on first run)
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
