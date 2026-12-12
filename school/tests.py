from django.test import RequestFactory, TestCase
from django.urls import reverse

from .admin import export_contact_messages_csv, export_registrations_csv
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


class AdminCsvExportTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_registration_export_returns_csv(self):
        registration = StudentRegistration.objects.create(
            full_name="Amina Yusuf",
            email="amina@example.com",
            phone="08012345678",
            course="Web Development",
        )
        response = export_registrations_csv(
            None,
            self.factory.get("/admin/"),
            StudentRegistration.objects.filter(pk=registration.pk),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv")
        self.assertIn("student-registrations.csv", response["Content-Disposition"])
        self.assertIn("Amina Yusuf", response.content.decode())
        self.assertIn("amina@example.com", response.content.decode())

    def test_contact_message_export_returns_csv(self):
        message = ContactMessage.objects.create(
            name="Amina Yusuf",
            email="amina@example.com",
            message="Please contact me.",
        )
        response = export_contact_messages_csv(
            None,
            self.factory.get("/admin/"),
            ContactMessage.objects.filter(pk=message.pk),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv")
        self.assertIn("contact-messages.csv", response["Content-Disposition"])
        self.assertIn("Please contact me.", response.content.decode())
