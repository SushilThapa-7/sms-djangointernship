# Student Management System (SMS)

## Project Structure

- **manage.py**: Command-line helper used to run Django commands such as `runserver`, `migrate`, and `createsuperuser` while setting the project's settings module.
- **config/settings.py**: Main configuration file for the project where installed apps, database settings, time zone, and static/media paths are defined.
- **config/urls.py**: Root URL router that maps incoming paths to views or forwards app-specific routes to each app's `urls.py`.
- **config/wsgi.py**: Entry point for synchronous WSGI web servers (such as Gunicorn) when deploying the application.
- **config/asgi.py**: Entry point for asynchronous ASGI servers (such as Uvicorn) handling async requests or WebSockets.
- **config/__init__.py**: Marks the `config` directory as a Python package.

## Post-Data-Entry Tests

### 1. Duplicate Enrollment Test
- **Steps:** In Admin → Enrollments → Add, selected a student and course that already
  have an enrollment (Laxmi Bista (24) + CIV102 - Surveying, status Dropped) and clicked Save.
- **Expected:** Save is blocked with a uniqueness error.
- **Result:** Pass. The admin showed "This student is already enrolled in this course." and the duplicate was not saved.

### 2. Department Delete (PROTECT) Test
- **Steps:** In Admin → Departments, tried to delete "Civil Engineering (CIVIL)", which has students assigned.
- **Expected:** Django blocks the delete because of `on_delete=PROTECT`.
- **Result:** Pass. The admin showed "Deleting the department 'CIVIL ENGINEERING (CIVIL)' would require deleting the following protected related objects" and listed 6 students. No delete confirmation button was offered, so the department and its students were not deleted.

## Screenshots

### Django Welcome Page
![Welcome](docs/screenshots/01_welcome.png)

### Admin Login
![Login](docs/screenshots/02_login.png)

### Dashboard
![Dashboard](docs/screenshots/03_dashboard.png)

### Departments
![Departments](docs/screenshots/04_departments.png)

### Students
![Students](docs/screenshots/05_students.png)

### Courses
![Courses](docs/screenshots/06_courses.png)

### Enrollments
![Enrollments](docs/screenshots/07_enrollments.png)

### Duplicate Enrollment Test
![Duplicate Enrollment Error](docs/screenshots/08_duplicate_test.png)

### Department Delete (PROTECT) Test
![Delete Protected](docs/screenshots/09_delete_protect_test.png)

# Student Management System (SMS) — Week 1

Django-based Student Management System built with modular apps (`departments`, `students`, `courses`), Jazzmin admin customization, relational integrity constraints, and populated test data.

## Tech Stack

- **Backend:** Django
- **Admin UI:** `django-jazzmin`
- **Image Field Support:** `Pillow`
- **Database:** SQLite (`db.sqlite3`)

## Setup & Run Locally

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Run Development Server

```bash
python manage.py runserver
```

## Project Structure

- `config/` - Project configuration
- `departments/` - Department management
- `students/` - Student management
- `courses/` - Course management
- `manage.py` - Django command-line utility
- `requirements.txt` - Project dependencies

## Author

Developed as part of the Week-1 Django Project.

## Week 2 Screenshots

![Mobile view](docs/screenshots/10_mobile_375.png)
![Mobile menu](docs/screenshots/11_mobile_menu.png)
![Tablet view](docs/screenshots/12_tablet_768.png)
![Desktop view](docs/screenshots/13_desktop_1280.png)
![Department validation](docs/screenshots/14_department_validation.png)
![Student validation](docs/screenshots/15_student_validation.png)