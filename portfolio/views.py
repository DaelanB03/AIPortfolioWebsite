from collections import defaultdict

from django.shortcuts import get_object_or_404, render

from .models import AboutProfile, ContactProfile, Project, ResumeProfile, Skill


def home(request):
    projects = Project.objects.filter(featured=True)[:3]
    return render(request, "portfolio/home.html", {"projects": projects})


def about(request):
    return render(request, "portfolio/about.html", {"about_profile": AboutProfile.current()})


def projects(request):
    projects = Project.objects.all()
    return render(request, "portfolio/projects.html", {"projects": projects})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, "portfolio/project_detail.html", {"project": project})


def skills(request):
    grouped_skills = defaultdict(list)
    for skill in Skill.objects.all():
        grouped_skills[skill.category].append(skill)
    return render(request, "portfolio/skills.html", {"grouped_skills": dict(grouped_skills)})


def resume(request):
    return render(request, "portfolio/resume.html", {"resume_profile": ResumeProfile.current()})


def contact(request):
    return render(request, "portfolio/contact.html", {"contact_profile": ContactProfile.current()})


