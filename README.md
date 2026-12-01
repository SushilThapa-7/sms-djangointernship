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