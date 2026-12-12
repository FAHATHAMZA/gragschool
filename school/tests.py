from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, StudentRegistration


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


class StudentRegistrationTests(TestCase):
    def test_valid_registration_is_saved(self):
        response = self.client.post(
            reverse("home"),
            {
                "form_type": "registration",
                "full_name": "Amina Yusuf",
                "email": "amina@example.com",
                "phone": "08012345678",
                "course": "Web Development",
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(StudentRegistration.objects.count(), 1)
        self.assertEqual(StudentRegistration.objects.get().full_name, "Amina Yusuf")

    def test_invalid_registration_is_not_saved(self):
        self.client.post(
            reverse("home"),
            {
                "form_type": "registration",
                "full_name": "",
                "email": "not-an-email",
                "phone": "",
                "course": "Web Development",
            },
        )
        self.assertEqual(StudentRegistration.objects.count(), 0)


class ContactMessageTests(TestCase):
    def test_valid_contact_message_is_saved(self):
        response = self.client.post(
            reverse("home"),
            {
                "form_type": "contact",
                "name": "Amina Yusuf",
                "email": "amina@example.com",
                "message": "Please send me more information.",
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().name, "Amina Yusuf")

    def test_invalid_contact_message_is_not_saved(self):
        self.client.post(
            reverse("home"),
            {
                "form_type": "contact",
                "name": "",
                "email": "invalid-email",
                "message": "",
            },
        )
        self.assertEqual(ContactMessage.objects.count(), 0)
