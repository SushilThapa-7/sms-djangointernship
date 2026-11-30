# Student Management System (SMS)

## Project Structure

- **manage.py**: Project chalauna ko lagi command-line tool ho; yasle `runserver`, `migrate`, `createsuperuser` jasta commands chalauna madat garchha[cite: 5].
- **config/settings.py**: Project ko main configuration file ho, jaha installed apps, database, timezone, ra media/static settings rakhinchha[cite: 5].
- **config/urls.py**: Root URL file ho, jasle incoming request lai kun app ko URL ma pathaune bhanera route garchha[cite: 5, 7].
- **config/wsgi.py**: Synchronous web server (jasto Gunicorn) sanga Django app connect garna entry point dinchha[cite: 5].
- **config/asgi.py**: Asynchronous server ya WebSockets ko lagi entry point ho (jasto Uvicorn)[cite: 5].
- **config/__init__.py**: `config` folder lai Python package banauchha[cite: 5].