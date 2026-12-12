from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_homepage_returns_successful_response(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)

    def test_homepage_uses_index_template(self):
        response = self.client.get(reverse("home"))

        self.assertTemplateUsed(response, "index.html")

    def test_homepage_contains_main_sections(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, "Grad School")
        for section in range(1, 7):
            with self.subTest(section=section):
                self.assertContains(response, f'data-section="section{section}"')
