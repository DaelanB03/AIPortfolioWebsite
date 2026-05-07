from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("chatbot", "Chatbot"),
        ("automation", "Automation"),
        ("agent", "AI Agent"),
        ("media", "Media AI"),
        ("machine-learning", "Machine Learning"),
        ("django", "Django"),
    ]

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    summary = models.CharField(max_length=220)
    business_problem = models.TextField()
    description = models.TextField()
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES)
    tools_used = models.TextField(help_text="Comma-separated list of tools")
    key_features = models.TextField(help_text="One feature per line")
    contribution = models.TextField()
    challenges = models.TextField()
    lessons_learned = models.TextField()
    image = models.CharField(max_length=120, blank=True, help_text="Static image filename or placeholder name")
    github_link = models.URLField(blank=True)
    demo_link = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("portfolio:project_detail", kwargs={"slug": self.slug})

    def tools_list(self):
        return [tool.strip() for tool in self.tools_used.split(",") if tool.strip()]

    def features_list(self):
        return [feature.strip() for feature in self.key_features.splitlines() if feature.strip()]

    def __str__(self):
        return self.title


class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80)
    confidence = models.PositiveSmallIntegerField(default=75)
    evidence = models.CharField(max_length=180)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name


class ContactProfile(models.Model):
    email = models.EmailField(blank=True)
    github_url = models.URLField("GitHub URL", blank=True)
    linkedin_url = models.URLField("LinkedIn URL", blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Contact Profile"
        verbose_name_plural = "Contact Profile"

    @classmethod
    def current(cls):
        profile, _created = cls.objects.get_or_create(pk=1)
        return profile

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return "Contact Profile"


class ResumeProfile(models.Model):
    name = models.CharField(max_length=120, default="Daelan Barker")
    hero_title = models.CharField(
        max_length=180,
        default="Interview-ready summary of AI, Python, and Django work.",
    )
    summary = models.TextField(
        default="Entry-level AI and Python developer focused on Django applications, AI-assisted workflows, automation, and clear technical communication."
    )
    technical_strengths = models.TextField(
        default="Python, Django, SQLite, HTML/CSS, Bootstrap, scikit-learn, LangChain, n8n, Google AI Studio, prompt design, CRUD workflows, authentication, data storytelling."
    )
    selected_projects = models.TextField(
        help_text="One project highlight per line.",
        default="Built a Django portfolio with database-backed project case studies.\nCreated a Campus SkillSwap marketplace with user accounts and skill listings.\nDeveloped AI workflow projects using chatbot, agent, automation, and media tools.",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Resume Profile"
        verbose_name_plural = "Resume Profile"

    @classmethod
    def current(cls):
        profile, _created = cls.objects.get_or_create(pk=1)
        return profile

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def selected_projects_list(self):
        return [item.strip() for item in self.selected_projects.splitlines() if item.strip()]

    def __str__(self):
        return "Resume Profile"


class AboutProfile(models.Model):
    hero_title = models.CharField(
        max_length=180,
        default="Technical builder, workflow translator, and steady problem-solver.",
    )
    story_heading = models.CharField(max_length=120, default="My Story")
    story_paragraph_one = models.TextField(
        default="I use Python, Django, AI agents, and automation tools to build useful systems that solve clear problems. This portfolio is organized around interview storytelling: what was built, why it mattered, what tradeoffs came up, and what I learned."
    )
    story_paragraph_two = models.TextField(
        blank=True,
        default="Across the course, my work moved from individual scripts and experiments into fuller applications: chatbots, LangChain agents, n8n workflows, media generation, machine learning notebooks, and a multi-page Django app.",
    )
    note_heading = models.CharField(max_length=120, default="How I Explain My Work")
    note_text = models.TextField(
        default="I focus on the user problem first, then walk through the technical design, the decisions I owned, and the measurable value the project could create for a team or customer."
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "About Profile"
        verbose_name_plural = "About Profile"

    @classmethod
    def current(cls):
        profile, _created = cls.objects.get_or_create(pk=1)
        return profile

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return "About Profile"


