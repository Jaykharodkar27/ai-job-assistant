# AI Resume & Job Matcher

A full-stack web application that uses the **Google Gemini API** to compare a resume against a job description and return a match score, key strengths, and missing skills or areas to improve.

## Tech Stack
* **Backend:** Python, Django 6.1.4, Django REST Framework, `django-cors-headers`
* **AI Layer:** Google GenAI Python SDK (`google-genai`, `gemini-3.5-flash-lite`)
* **Frontend:** HTML, JavaScript (`fetch` API), Tailwind CSS
* **Database:** SQLite (local development)

## Project Structure
```text
ai_job_assistant/
├── backend/         # Django project settings and root URLs
├── matcher/         # App containing MatchAnalysis model, serializer, and AI API view
├── frontend/        # index.html UI (Tailwind CSS + fetch API)
├── manage.py
├── requirements.txt
└── .gitignore


