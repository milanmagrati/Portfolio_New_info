# Milan Magrati — AI Engineer Portfolio (Django + HTML/CSS/JS)

A modern, database-backed AI Engineer portfolio website built with **Python Django**, semantic **HTML5**, bespoke **CSS3** (Precision Obsidian & Electric Cyan design system), and **Vanilla JavaScript**.

## Identity & Highlights
- **Name:** Milan Magrati
- **Profession:** AI Engineer
- **Education:** Bachelor of Engineering in Information Technology (B.E. IT)
- **Interactive Features:**
  - Cursor-reactive Neural Network `<canvas>` background in the hero section
  - Interactive `milan@ai-engine` CLI terminal widget (`whoami`, `education`, `skills`, `projects`, `contact`)
  - Filterable Technical Stack & Featured AI Architectures backed by Django models
  - Project Architecture Deep-Dive Modal
  - Real Django AJAX Contact Form (`POST /api/contact/`) with CSRF protection & SQLite persistence
  - Full Django Admin (`/admin/`) to edit profile, projects, skills, timeline, and read incoming messages

## Quick Start

```powershell
# 1. Run database migrations
.\.venv\Scripts\python.exe manage.py migrate

# 2. Seed portfolio data (Milan Magrati profile, skills, projects, timeline)
.\.venv\Scripts\python.exe manage.py seed_portfolio

# 3. Start the development server
.\.venv\Scripts\python.exe manage.py runserver
```

Then open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

### Optional: Create a Django Admin Superuser
```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```
Visit `http://127.0.0.1:8000/admin/` to update your email, social links, bio, projects, or view submitted contact messages.
