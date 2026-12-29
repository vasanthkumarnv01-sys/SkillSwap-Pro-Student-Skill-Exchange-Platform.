# SkillSwap — Student Skill Exchange Platform

SkillSwap helps students learn from each other. Members list the skills they can teach and the skills they want to learn, discover suitable peers, and manage exchange requests.

## Features
- Student registration and login
- Personal profile with bio, teach skills, and learn skills
- Dashboard with exchange statistics and suggested peer matches
- Browse and search students by teaching skill
- Send, accept, and decline skill-exchange requests
- Django admin for managing platform data

## Technology
- Python 3.12
- Django 5.2
- HTML, CSS, and Django templates
- PostgreSQL in production; SQLite for local development
- WhiteNoise for static assets
- Vercel deployment

## Run locally
```bash
git clone https://github.com/vasanthkumarnv01-sys/SkillSwap-Pro-Student-Skill-Exchange-Platform..git
cd SkillSwap-Pro-Student-Skill-Exchange-Platform.
python -m venv .venv
# Activate .venv, then:
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Deploy to Vercel
Import this repository into Vercel. Vercel detects Django from `manage.py` and the WSGI entrypoint. Add these Environment Variables for Production and Preview as required:

- `DJANGO_SECRET_KEY`: long random secret
- `DJANGO_DEBUG`: `False`
- `DATABASE_URL`: persistent PostgreSQL connection URL (required for production)
- `DJANGO_ALLOWED_HOSTS`: `.vercel.app,localhost,127.0.0.1`
- `CSRF_TRUSTED_ORIGINS`: `https://*.vercel.app`

Then redeploy. Do not use SQLite for production on Vercel because its filesystem is not persistent.

## Run tests
```bash
python manage.py check
python manage.py test
```

## Author
Vasanth Kumar
