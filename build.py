"""Vercel build hook: verify production configuration and apply Django migrations."""
import os
import subprocess
import sys

if not os.environ.get("DJANGO_SECRET_KEY"):
    raise SystemExit("Missing DJANGO_SECRET_KEY. Add it in Vercel → Project Settings → Environment Variables.")

if not os.environ.get("DATABASE_URL"):
    raise SystemExit("Missing DATABASE_URL. Add a persistent PostgreSQL database URL in Vercel before deploying.")

subprocess.check_call([sys.executable, "manage.py", "check", "--deploy"])
subprocess.check_call([sys.executable, "manage.py", "migrate", "--noinput"])
