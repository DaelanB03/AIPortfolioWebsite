# AI Portfolio Website

A Django final project portfolio for presenting AI coursework in a professional mock-interview format.

## Required Pages

- Home
- About
- Projects
- Individual project detail pages
- Skills
- Resume
- Contact

## Included Projects

- Chatbot Project
- n8n Agent Workflow Project
- LangChain Agent Project
- Google AI Studio Media Project
- Machine Learning Project (scikit-learn)
- Campus SkillSwap Django Project

## Run Locally

```powershell
cd AIPortfolioWebsite
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Admin / Authentication

This project uses Django's built-in authentication routes and admin. To create an admin user:

```powershell
python manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/` to edit projects and skills.

## Verification

```powershell
python manage.py check
python manage.py test
```
