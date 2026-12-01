# Student Management System (SMS)

## Project Description

The Student Management System is a Django-based web application developed to manage student information, departments, courses, and student enrollments. It provides an organized way to store and manage academic records through an admin panel.

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Admin Dashboard:** Django Jazzmin
- **Frontend:** HTML, CSS
- **Version Control:** Git and GitHub

## Setup Instructions

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/Nirajmalla123/sms-django-internship.git
cd sms-django-internship
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Required Packages

```bash
pip install -r requirements.txt
```

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser

```bash
python manage.py createsuperuser
```

Enter your username, email, and password.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

http://127.0.0.1:8000/admin/

Log in using your superuser credentials.

## Project Structure

The project is divided into different apps and files to keep the code organized and make it easier to maintain.

- **sms_project/** – This folder contains the main files needed to configure and run the Django project.
- **settings.py** – This file is used to manage project settings, such as database connections and installed apps.
- **urls.py** – It contains the URLs of the project and helps decide which page should open when a user visits a particular URL.
- **asgi.py** – This file is used to run the project with ASGI-compatible servers.
- **wsgi.py** – It helps connect the Django project with a web server when deploying the application.
- **manage.py** – This file is used to run Django commands, such as starting the server, creating apps, and handling database migrations.
- **students/** – This folder contains the files and code related to managing student records.