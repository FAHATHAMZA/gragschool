# GRAGSCHOOL

A Django-powered school website.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the website and http://127.0.0.1:8000/admin/ for Django admin.

Set DJANGO_SECRET_KEY, DJANGO_DEBUG and DJANGO_ALLOWED_HOSTS in your shell environment before deployment. Django does not load .env automatically.

## Structure
- good/: Django project configuration
- school/: Django app and templates
- static/: frontend CSS, JavaScript, images, fonts and vendor assets
