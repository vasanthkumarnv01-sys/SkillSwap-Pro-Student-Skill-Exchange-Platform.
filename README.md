# SkillSwap — AI-powered Student Skill Exchange Platform

SkillSwap helps students exchange knowledge, discover peers and manage skill requests. The AI Learning Assistant adds an AI tutor and personalized learning roadmaps.

## AI features
- AI tutor for programming and learning questions.
- Personalized six-week roadmap with weekly goals, exercises, a portfolio project and checkpoints.
- Profile-aware guidance using the signed-in student's teach/learn skills.
- API credentials remain server-side and are stored in environment variables.

The integration uses an OpenAI-compatible Chat Completions API. Defaults: OpenAI API base `https://api.openai.com/v1`, model `gpt-4o-mini`. Optional settings: `OPENAI_API_BASE_URL`, `OPENAI_MODEL`.

## Configure AI on Vercel
In Vercel, open **Project Settings → Environment Variables** and add:
- `OPENAI_API_KEY` = your provider API key
- `OPENAI_MODEL` = `gpt-4o-mini` (optional)
- `OPENAI_API_BASE_URL` = `https://api.openai.com/v1` (optional)

Apply to Production and Preview as needed, save, then redeploy. Never commit the API key to GitHub.

## Run locally
```bash
python -m venv .venv
# Activate the virtual environment
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Set `OPENAI_API_KEY` in your shell before using the AI tutor. Open `/ai-assistant/` after logging in.

## Deploy to Vercel
Vercel detects Django from `manage.py` and the WSGI entrypoint. Add:
- `DJANGO_SECRET_KEY`: long random secret
- `DJANGO_DEBUG`: `False`
- `DATABASE_URL`: persistent PostgreSQL connection URL
- `DJANGO_ALLOWED_HOSTS`: `.vercel.app,localhost,127.0.0.1`
- `CSRF_TRUSTED_ORIGINS`: `https://*.vercel.app`
- `OPENAI_API_KEY`: AI provider key

Redeploy after environment variable changes. Do not use SQLite for production because Vercel's filesystem is not persistent.

## Main routes
- `/` Home
- `/register/` Registration
- `/login/` Login
- `/dashboard/` Student dashboard
- `/profile/` Profile and skills
- `/browse/` Explore students
- `/ai-assistant/` AI tutor and learning roadmap
- `/swap/requests/` Exchange requests

## Author
Vasanth Kumar
