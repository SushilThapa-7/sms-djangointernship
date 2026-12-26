# Student Management System (SMS)

A Django 5.2 LTS Student Management System built across Weeks 1–3 of the Django Internship Program. It features modular apps (`departments`, `students`, `courses`), full CRUD with validation, GET-based search/filtering/sorting with pagination, a summary dashboard, Jazzmin admin customization, profile image uploads, class-based student views, and WhiteNoise static file serving.

## Features
- **Full CRUD:** Create, Read, Update, and Delete for Students, Departments, Courses, and Enrollments with POST-only delete confirmations and `django.contrib.messages` feedback.
- **Search, Filtering & Sorting:** Combined GET query parameters with whitelisted sort keys and elided pagination on Students and Courses.
- **Dashboard:** Summary stat cards, recent student registrations, and recent enrollments.
- **Admin & Media:** Customized Jazzmin Django Admin and student profile image uploads via `Pillow`.
- **Relational Integrity:** `PROTECT` on `Student.department` and `UniqueConstraint` preventing duplicate enrollments.

## Tech Stack
- **Backend:** Python 3.10+ (developed with Python 3.14), Django 5.2 LTS
- **Admin UI:** `django-jazzmin`
- **Image Field Support:** `Pillow`
- **Static Files:** `whitenoise` (>= 6.8)
- **Frontend:** Django Templates + Tailwind CSS (CDN)
- **Database:** SQLite3 (`db.sqlite3`)

## Setup & Run Locally

### 1. Clone & Create Virtual Environment
```bash
git clone [https://github.com/SushilThapa-7/sms-djangointernship.git](https://github.com/SushilThapa-7/sms-djangointernship.git)
cd sms-djangointernship
python -m venv venv