# Student Management System (SMS)

## Project Description

The Student Management System is a Django-based web application developed to manage student information, departments, courses, and student enrollments. It provides an organized way to store and manage academic records through an admin panel.

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Admin Dashboard:** Django Jazzmin
- **Frontend:** HTML, Tailwind CSS (CDN), JavaScript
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

[http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

Log in using your superuser credentials.

## Project Structure

The project is divided into different apps and files to keep the code organized and make it easier to maintain.

- **sms_project/** – Contains the main configuration files of the Django project.
- **departments/** – Handles department-related information.
- **students/** – Contains the code for managing student records.
- **courses/** – Handles course information and student enrollments.
- **manage.py** – Used to execute Django commands and manage the project.
- **requirements.txt** – Contains the Python packages required to run the project.
- **README.md** – Provides information about the project and instructions for setting it up.
- **docs/screenshots/** – Stores screenshots of the customized admin panel.

## Model Overview

The project contains four main models:

### 1. Department

Stores department information, including:

- Department name
- Department code
- Description
- Creation date

### 2. Student

Stores student details, including:

- Full name
- Email
- Roll number
- Department
- Date of birth
- Phone number
- Profile image
- Joining date
- Active status

### 3. Course

Stores information about available courses, including:

- Course title
- Course code
- Department
- Description
- Credit hours
- Creation date

### 4. Enrollment

Connects students with their selected courses. It includes:

- Student
- Course
- Enrollment date
- Enrollment status (Enrolled, Completed, Dropped)

A unique consDepartment Listtraint is also applied to prevent the same student from enrolling in the same course more than once.

## Admin Panel Customization (Task 6)

The Django admin panel has been customized using Jazzmin to make it more attractive and easier to navigate.

The following customizations have been implemented:

- Changed the admin site title, header, and branding.
- Applied a different color theme and navbar style.
- Added navigation links for different models.
- Added icons for departments, students, courses, and enrollments.
- Configured search fields, filters, displayed columns, and ordering for each model.
- Set timestamp fields as read-only in the admin forms.
- Customized the admin login page and dashboard appearance.


## Dashboard Implementation (Week 3)

The application includes a responsive dashboard built using Django templates and Tailwind CSS.

### Dashboard Features

- Five summary cards showing student, department, course, and enrollment statistics.
- Recent five student registrations.
- Recent five enrollments.
- Responsive navigation bar and sidebar.
- Mobile sidebar toggle.
- Responsive tables with horizontal scrolling on smaller screens.

### Dashboard Screenshots

#### Desktop Dashboard
![Dashboard Desktop](docs/screenshots/dashboard-desktop.png)

#### Mobile Dashboard
![Dashboard Mobile](docs/screenshots/dashboard-mobile.png)


### Admin Screenshots 

Screenshots of the customized admin panel are available in the `docs/screenshots/` folder.

- Login Page
- Admin Dashboard
- Department list
* Student List
* Course List
* Enrollment List


## WhiteNoise Verification


### 1. Static File Response Headers

Command:
``` 
curl.exe -I http://127.0.0.1:8000/static/admin/css/base.css
```
Output:```
HTTP/1.1 200 OK
Date: Mon, 07 Dec 2026 12:44:07 GMT
Server: WSGIServer/0.2 CPython/3.13.5
Content-Type: text/css; charset="utf-8"
Cache-Control: max-age=60, public
Access-Control-Allow-Origin: *
Vary: Accept-Encoding
Last-Modified: Mon, 07 Dec 2026 11:48:03 GMT
ETag: "6b164c17-5fda"
Content-Length: 24538
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin ```




### 2. Compressed delivery: expect "Content-Encoding: gzip"


Command:
```
 curl -I -H "Accept-Encoding: gzip" http://127.0.0.1:8000/static/admin/css/base.css
```
Output:
```
HTTP/1.1 200 OK
Date: Mon, 07 Dec 2026 15:49:31 GMT
Server: WSGIServer/0.2 CPython/3.13.5
Content-Type: text/css; charset="utf-8"
Cache-Control: max-age=60, public
Access-Control-Allow-Origin: *
Vary: Accept-Encoding
Last-Modified: Mon, 07 Dec 2026 11:48:03 GMT
ETag: "6b164c17-5fda"
Content-Length: 5357
Content-Encoding: gzip
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin
 ```


### 3.Media is NOT served while DEBUG=False: expect HTTP 404


Command:
``` 
curl -I http://127.0.0.1:8000/media/students/Leo.jpg
```
Output:
```
HTTP/1.1 404 Not Found
Date: Mon, 07 Dec 2026 15:52:55 GMT
Server: WSGIServer/0.2 CPython/3.13.5
Content-Type: text/html; charset=utf-8
X-Frame-Options: DENY
Content-Length: 179
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin
 ```

## Responsive Layout Testing

### Mobile View (375px)
![Mobile View](docs/screenshots/mobile.png)

### Tablet View (768px)
![Tablet View](docs/screenshots/tablet.png)

### Desktop View (1280px)
![Desktop View](docs/screenshots/desktop.png)


### Pagination Behavior

The Student List has two pagination implementations:

- **Function-Based View (FBV):** Uses Django's `Paginator.get_page()`. Invalid page numbers, such as `?page=999` or `?page=abc`, are handled gracefully. It displays the last or first available page, respectively.
- **Class-Based View (CBV):** Uses Django's built-in `ListView` pagination. Invalid page numbers return HTTP 404.

Both implementations display 10 students per page.


## Screenshots

All application screenshots are available in [`docs/screenshots/`](docs/screenshots/).

| Page | Screenshot |
|---|---|
| Dashboard | [View](docs/screenshots/dashboard.png) |
| Student List | [View](docs/screenshots/student-lst.png) |
| Department List | [View](docs/screenshots/department-lst.png) |
| Course List | [View](docs/screenshots/course-lst.png) |
| Enrollment List | [View](docs/screenshots/enrollment-lst.png) |
| Student Detail | [View](docs/screenshots/student-detail.png) |
| Student Form | [View](docs/screenshots/student-form.png) |
| Student Pagination | [View](docs/screenshots/student-pagination.png) |
| Department Form | [View](docs/screenshots/department-form.png) |
| Department Delete Conformation | [View](docs/screenshots/department-delete-conformation.png) |
| Enrollment Form | [View](docs/screenshots/enrollment-form.png) |
| Enrollment Delete Conformation | [View](docs/screenshots/enrollment-delete-conformation.png) |
| Mobile Sidebar | [View](docs/screenshots/mobile-sidebar.png) |