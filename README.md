# Student Management System (SMS)

## Project Structure

- **manage.py**: Command-line helper used to run Django commands such as `runserver`, `migrate`, and `createsuperuser` while setting the project's settings module.
- **config/settings.py**: Main configuration file for the project where installed apps, database settings, time zone, and static/media paths are defined.
- **config/urls.py**: Root URL router that maps incoming paths to views or forwards app-specific routes to each app's `urls.py`.
- **config/wsgi.py**: Entry point for synchronous WSGI web servers (such as Gunicorn) when deploying the application.
- **config/asgi.py**: Entry point for asynchronous ASGI servers (such as Uvicorn) handling async requests or WebSockets.
- **config/__init__.py**: Marks the `config` directory as a Python package.