"""
Configuration Template — copy this file to job_agent/config.py and fill in your details.
Secrets (API keys) go in .env — see .env.example

DO NOT commit config.py or .env to Git
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    # ─── Your Profile ───────────────────────────────────────────
    YOUR_NAME = "Markus Ingierd"
    YOUR_EMAIL = "markus.ingierd@gmail.com"
    YOUR_PHONE = "+47 910 00 272"
    YOUR_LOCATION = "Oslo, Norway"
    YOUR_LINKEDIN = "https://www.linkedin.com/in/markus-ingierd-183569369/"
    YOUR_PORTFOLIO = ""

    # ─── Your CV ────────────────────────────────────────────────
    CV_PATH_NO = BASE_DIR / "my_cv/cvMarkus.pdf"
    CV_PATH_EN = BASE_DIR / "my_cv/cvMarkus.pdf"
    CV_DEFAULT_LANG = "no"

    # ─── Professional Profile (used by job matcher) ─────────────
    PROFESSIONAL_PROFILE = """
ROLE: Junior Software Developer / IT Graduate

SKILLS:
- Java
- JavaScript
- HTML/CSS
- SQL / Databases (PostgreSQL, MySQL)
- Git / Version Control
- Basic cloud/DevOps awareness
- Problem solving and debugging

EXPERIENCE LEVEL: Junior / New Graduate

PREFERRED: Oslo, Norway — open to remote/hybrid/on-site

IDEAL JOB:
- Entry-level developer, junior consultant, trainee, or graduate programme
- Any coding-related position (frontend, backend, full-stack, database, DevOps)
- Frontend (React, JavaScript, HTML/CSS), backend (Python, Java, C#, Node.js), or full-stack
- Database administration, data engineering, or DevOps
- Companies with structured onboarding for new graduates
- Companies that invest in junior talent and mentorship
- Open to both startups and larger companies

NOT INTERESTED IN:
- Pure management roles with no coding
- Unpaid internships
- Senior/lead roles requiring 5+ years experience
- Sales or pure customer support roles
"""

    # ─── Background Summary (used by cover letter generator) ────
    BACKGROUND_SUMMARY = """
Newly graduated IT student from [your school name] with hands-on
experience in [mention 2-3 specific projects or technologies from school,
e.g. "building a web app with React and Node.js, database design in
PostgreSQL, and a group project using agile methods"]. Strong
problem-solver who enjoys turning ideas into working code. Eager to
join a team where I can learn from experienced developers while
contributing to real products.
"""

    # ─── Job Search ─────────────────────────────────────────────
    SEARCH_QUERIES = [
        "utvikler",
        "developer",
        "frontend utvikler",
        "backend utvikler",
        "fullstack utvikler",
        "junior utvikler",
        "software engineer",
        "IT konsulent",
        "programmerer",
        "webutvikler",
        "systemutvikler",
        "database",
        "devops",
    ]

    SEARCH_LOCATIONS = []

    # ─── Filtering ───────────────────────────────────────────────
    MIN_MATCH_SCORE = 4
    MAX_APPLICATIONS_PER_RUN = 15
    EXCLUDE_KEYWORDS = [
        "CEO",
        "CTO",
        "VP",
        "Director",
        "leder",
        "avdelingsleder",
    ]

    # ─── AI Provider ─────────────────────────────────────────────
    # "gemini" (free tier) or "anthropic" (requires billing)
    AI_PROVIDER = "gemini"
    AI_MODEL = "gemini-2.0-flash"   

    # ─── Storage ─────────────────────────────────────────────────
    OUTPUT_DIR = BASE_DIR / "applications"
    DB_PATH = BASE_DIR / "tracker.db"

    # ─── Notifications ───────────────────────────────────────────
    NOTIFICATION_METHOD = "email"
    NOTIFY_EMAIL = "markus.ingierd@gmail.com"

    # ─── Schedule ────────────────────────────────────────────────
    SCHEDULE_TIME = "08:00"

    # ─── Job Boards ──────────────────────────────────────────────
    FINN_ENABLED = True
    NAV_ENABLED = True
    INDEED_ENABLED = False

    # ─── Application Behaviour ───────────────────────────────────
    DELAY_BETWEEN_APPLICATIONS = 30
    HEADLESS_BROWSER = False
    AUTO_SUBMIT = False

    # ─── API Keys ────────────────────────────────────────────────
    GEMINI_API_KEY = "AIzaSyALT3vTNReMPGyZHPa1misW4uF1iUl7I-c"  
    import os
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")   # Get free key: https://aistudio.google.com/apikey
    ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
    GMAIL_APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD", "")
