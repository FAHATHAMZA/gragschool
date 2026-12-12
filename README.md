# GRAGSCHOOL

A Django-powered school website with public student registration, contact messages, course management, student records, a staff dashboard and CSV exports.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the public website, http://127.0.0.1:8000/dashboard/ for the staff dashboard, and http://127.0.0.1:8000/admin/ for Django administration.

## Student management

1. Sign in to Django Admin with a staff/superuser account.
2. Create courses under **Courses**. Each course has a unique name and code, optional description and duration, a fee, and an active status.
3. Add student records under **Students**, including a unique admission number and a course.
4. The staff dashboard at `/dashboard/` shows student, course, registration and unread-message totals.
5. Select student rows and use **Export selected students as CSV** to download student records.

A course with enrolled students cannot be deleted; this protects historical student records.

## Registration and contact enquiries

Public visitors can submit the homepage registration and contact forms. Submissions are stored in the database and can be reviewed in Django Admin. Registration and contact records can also be exported as CSV.

## Tests

Run the automated test suite with:

```powershell
python manage.py test
python manage.py makemigrations --check --dry-run
python manage.py check
```

## Deployment configuration

Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` and `DJANGO_ALLOWED_HOSTS` in your hosting environment before deployment. Django does not load `.env` automatically. Do not deploy with the development fallback secret key or `DEBUG=True`.

## Project structure

- `good/`: Django project configuration
- `school/`: Django app, models, forms, admin, views and templates
- `static/`: frontend CSS, JavaScript, images, fonts and vendor assets
- `.github/workflows/`: automated Django checks on GitHub Actions
