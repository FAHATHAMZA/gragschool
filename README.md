# GRAGSCHOOL

A Django-powered school website with student registration and contact-message handling.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the website and http://127.0.0.1:8000/admin/ for Django admin.

## Admin features

1. Sign in at `/admin/` using the superuser account you created locally.
2. Open **Student registrations** to review, search, and filter submitted registrations.
3. Select registration rows and choose **Export selected registrations as CSV** from the Actions menu to download them.
4. Open **Contact messages** to review incoming messages, search them, and mark them as read.
5. Select contact-message rows and choose **Export selected contact messages as CSV** to download them.

CSV exports include only the records selected in the admin list.

## Tests

Run the automated test suite with:

```powershell
python manage.py test
```

## Deployment configuration

Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` and `DJANGO_ALLOWED_HOSTS` in your hosting environment before deployment. Django does not load `.env` automatically.

## Project structure

- `good/`: Django project configuration
- `school/`: Django app, models, forms, admin and templates
- `static/`: frontend CSS, JavaScript, images, fonts and vendor assets
- `.github/workflows/`: automated Django checks on GitHub Actions
