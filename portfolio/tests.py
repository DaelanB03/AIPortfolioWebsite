from django.test import TestCase
from django.urls import reverse

from .models import Project, Skill


class PortfolioPageTests(TestCase):
    def setUp(self):
        self.project = Project.objects.create(
            title="Example AI Project",
            summary="A short summary for testing.",
            business_problem="A real business problem goes here.",
            description="Project description.",
            category="chatbot",
            tools_used="Python, Django",
            key_features="Feature one\nFeature two",
            contribution="Built the project.",
            challenges="Handled uncertainty.",
            lessons_learned="Learned Django testing.",
            featured=True,
        )
        Skill.objects.create(name="Python", category="Programming", confidence=90, evidence="Used in project work.")

    def test_core_pages_load(self):
        route_names = ["home", "about", "projects", "skills", "resume", "contact"]
        for route_name in route_names:
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(f"portfolio:{route_name}"))
                self.assertEqual(response.status_code, 200)

    def test_project_detail_loads(self):
        response = self.client.get(self.project.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Business Problem")
        self.assertContains(response, self.project.title)

    def test_project_helpers_parse_lists(self):
        self.assertEqual(self.project.tools_list(), ["Python", "Django"])
        self.assertEqual(self.project.features_list(), ["Feature one", "Feature two"])
