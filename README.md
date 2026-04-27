# Doctor Appointment System

A web-based Doctor Appointment System developed using Python and Django. This application allows patients to book appointments with doctors, manage schedules, and improve the efficiency of healthcare service management.

---

## Features

* Patient registration and authentication
* Doctor registration and profile management
* Appointment booking functionality
* Dashboard for patients and doctors
* Basic notification system
* Secure login and logout system

---

## Tech Stack

* Backend: Python, Django
* Frontend: HTML, CSS, Bootstrap
* Database: SQLite
* Version Control: Git and GitHub

---

## Project Structure

```
Doctor-Appointment-System/
│── core/
│── templates/
│── static/
│── db.sqlite3
│── manage.py
```

---

## Installation and Setup

Follow the steps below to run the project locally:

### 1. Clone the repository

```
git clone https://github.com/kavyapatel20/Doctor-Appointment-System.git
cd Doctor-Appointment-System
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate virtual environment

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Run migrations

```
python manage.py migrate
```

### 6. Start the server

```
python manage.py runserver
```

### 7. Open in browser

```
http://127.0.0.1:8000/
```

---

## Future Improvements

* Integration of payment gateway
* Email and SMS notifications
* Improved UI/UX design
* Deployment on cloud platform

---

## Contributing

Contributions are welcome. You can fork the repository and submit a pull request.

---

## License

This project is open-source and available under the MIT License.
