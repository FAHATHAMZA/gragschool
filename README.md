# GRAGSCHOOL

GRAGSCHOOL is a Django-powered school website and student-management portfolio project. It includes public registration and contact forms, course and student records, a staff-only dashboard, Django Admin, CSV exports, automated tests, and production deployment configuration.

## Features

- Public homepage with student registration and contact forms.
- Registration and contact submissions saved to the database.
- Course records with unique course names and codes.
- Student profiles with unique admission numbers and course relationships.
- Staff-only dashboard with student, course, registration and message counts.
- Django Admin search, filters and CSV export actions.
- Automated Django checks and tests through GitHub Actions.
- PostgreSQL support and WhiteNoise static-file serving for deployment.

## Local setup (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Public website: http://127.0.0.1:8000/
- Staff dashboard: http://127.0.0.1:8000/dashboard/
- Django Admin: http://127.0.0.1:8000/admin/

Django does not automatically load the `.env` file. Set the variables in your terminal or hosting provider's environment settings. For local development, the default SQLite database is used when `DATABASE_URL` is not set.

## Managing courses and students

1. Sign in to Django Admin using a staff or superuser account.
2. Create courses under **Courses**. Course names and codes must be unique.
3. Add student records under **Students**, including a unique admission number and a selected course.
4. Open `/dashboard/` to review summary counts and recent records.
5. Select records in the relevant Admin list and choose a CSV export action.

Courses with enrolled students cannot be deleted, protecting existing student records.

## Automated checks

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

## Deployment preparation

The repository includes a `Procfile` and `build.sh` for a Python-compatible host such as Render.

Configure these environment variables in the hosting dashboard:

- `DJANGO_SECRET_KEY`: a newly generated, private secret key.
- `DJANGO_DEBUG`: set to `False`.
- `DJANGO_ALLOWED_HOSTS`: your actual deployed hostname(s), comma-separated.
- `DJANGO_CSRF_TRUSTED_ORIGINS`: full HTTPS origin(s), comma-separated, when required by your host.
- `DATABASE_URL`: a managed PostgreSQL connection URL. Use persistent PostgreSQL for production; do not rely on a host's temporary filesystem for SQLite data.

The build command is `bash build.sh`; the start command is `gunicorn good.wsgi:application`. The build collects static assets and applies migrations. Create the first administrator with the host's one-off shell using `python manage.py createsuperuser`.

Optional SMTP settings (`EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, and `DEFAULT_FROM_EMAIL`) can be configured when email delivery is implemented. The current contact form stores messages in the database; it does not send email notifications.

Do not commit real secrets, database credentials, or customer/student personal data. Before using this project with a real school, complete browser testing, privacy review, backups, monitoring and deployment-specific security checks.

## Project structure

- `good/`: Django project configuration
- `school/`: application models, forms, views, admin and tests
- `school/templates/`: public homepage and staff dashboard
- `school/migrations/`: database schema history
- `static/`: frontend CSS, JavaScript, images, fonts and vendor assets
- `.github/workflows/`: automated checks on GitHub
