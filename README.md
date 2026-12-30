# Milan Magrati — AI Engineer Portfolio (Django + HTML/CSS/JS)

A modern, database-backed AI Engineer portfolio website built with **Python Django**, semantic **HTML5**, bespoke **CSS3** (Precision Obsidian & Electric Cyan design system), and **Vanilla JavaScript** — ready for local development or production deployment on **Vercel + Supabase (PostgreSQL)**.

## Identity & Highlights
- **Name:** Milan Magrati
- **Profession:** AI Engineer
- **Education:** Bachelor of Engineering in Information Technology (B.E. IT)
- **Interactive Features:**
  - Cursor-reactive Neural Network `<canvas>` background in the hero section
  - Interactive `milan@ai-engine` CLI terminal widget (`whoami`, `education`, `skills`, `projects`, `contact`)
  - Filterable Technical Stack & Featured AI Architectures backed by Django models
  - Project Architecture Deep-Dive Modal
  - Real Django AJAX Contact Form (`POST /api/contact/`) with CSRF protection & DB persistence
  - Full Django Admin (`/admin/`) to edit profile, projects, skills, timeline, and read incoming messages

## Local Development

```powershell
# 1. Run database migrations
.\.venv\Scripts\python.exe manage.py migrate

# 2. Seed portfolio data
.\.venv\Scripts\python.exe manage.py seed_portfolio

# 3. Start the development server
.\.venv\Scripts\python.exe manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## Deploying to Vercel + Supabase (PostgreSQL)

1. **Create a Supabase Project** at https://supabase.com and copy the **Transaction Pooler** URI (port `6543`).
2. **Initialize Supabase tables & seed data once** from your machine:
   ```powershell
   $env:DATABASE_URL="postgresql://postgres.<project-ref>:<password>@aws-0-<region>.pooler.supabase.com:6543/postgres"
   .\.venv\Scripts\python.exe manage.py migrate
   .\.venv\Scripts\python.exe manage.py seed_portfolio
   .\.venv\Scripts\python.exe manage.py createsuperuser
   ```
3. **Import this repo in Vercel** (https://vercel.com) and set these Environment Variables (matching your local `.env` file, with `DEBUG=False`):
   - `SECRET_KEY` — a strong random secret string
   - `DEBUG` — `False`
   - `ALLOWED_HOSTS` — `.vercel.app`
   - `DATABASE_URL` — your Supabase Transaction Pooler URI
4. **Click Deploy** — Vercel uses `vercel.json` + `config/wsgi.py` (`app`) and WhiteNoise serves all static assets automatically.
