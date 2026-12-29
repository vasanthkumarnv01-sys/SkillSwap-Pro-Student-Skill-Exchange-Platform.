# SkillSwap — Student Skill Exchange Platform

A Django application for students to teach skills, discover learning partners, and arrange peer-to-peer skill exchanges.

## Included pages
- `/` — landing page
- `/register/` and `/login/` — account creation and authentication
- `/profile/` — choose skills to teach and learn
- `/browse/` — discover members and filter by skill
- `/swap/send/<user_id>/` — send an exchange request
- `/swap/requests/` — view received and sent requests
- `/admin/` — Django administration

## Deploy on Vercel

This repository is configured as a Django Python serverless application.

1. In Vercel, import this GitHub repository: `vasanthkumarnv01-sys/SkillSwap-Pro-Student-Skill-Exchange-Platform.`
2. Set the **Root Directory** to the repository root.
3. Leave the Framework Preset as **Other**. Do not set a frontend build command or output directory.
4. Add these Environment Variables in Vercel (Project → Settings → Environment Variables):
   - `DJANGO_SECRET_KEY`: a long, random secret value.
   - `DJANGO_DEBUG`: `False`.
   - `DATABASE_URL`: a PostgreSQL connection URL from a hosted database (Neon or another PostgreSQL provider).
5. Redeploy after saving the environment variables. The Vercel build hook checks the production settings and runs Django migrations automatically.

Vercel detects Django from the root-level `manage.py`, `requirements.txt`, and `WSGI_APPLICATION` setting. The project uses Vercel's native Django framework support; no custom `vercel.json` or `/api` handler is needed. Vercel collects and serves files from `STATIC_ROOT` at `STATIC_URL` during the build.

### Database setup

Vercel serverless functions do not provide persistent local disk storage. The SQLite database fallback under `/tmp` is only for a temporary preview and can be reset between function instances. For real accounts, profiles, and exchange requests, configure a persistent PostgreSQL database and set `DATABASE_URL`.

The build hook runs `python manage.py migrate --noinput` against `DATABASE_URL` on each deployment, so the tables and starter skill list are created automatically. To create an admin login, pull the Vercel environment variables locally with `vercel env pull` and then run:
```bash
python manage.py createsuperuser
```

Do not commit database files, credentials, or `.env` files.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Notes
- Users need to register and log in before accessing their profile, browsing members, or exchanging skills.
- Add available skills through Django admin before users can select skills in their profiles.
- Uploaded profile images are not persistent on Vercel's temporary filesystem. Use object storage before enabling persistent user uploads in production.