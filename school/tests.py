from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase
from django.urls import reverse

from .admin import export_contact_messages_csv, export_registrations_csv, export_students_csv, safe_csv_value
from .models import ContactMessage, Course, Student, StudentRegistration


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
    def setUp(self):
        Course.objects.create(name="Web Development", code="WEB101")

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


class StudentManagementTests(TestCase):
    def setUp(self):
        self.course = Course.objects.create(name="Web Development", code="WEB101", duration="6 months", fee="50000")
        self.student = Student.objects.create(
            admission_number="GR-2026-001",
            full_name="Amina Yusuf",
            email="amina@example.com",
            phone="08012345678",
            course=self.course,
        )

    def test_student_is_linked_to_course(self):
        self.assertEqual(self.student.course, self.course)
        self.assertEqual(self.course.students.count(), 1)

    def test_course_cannot_be_deleted_while_students_are_enrolled(self):
        from django.db.models import ProtectedError

        with self.assertRaises(ProtectedError):
            self.course.delete()

    def test_staff_dashboard_shows_management_counts(self):
        user = get_user_model().objects.create_user(username="staff", password="Strong-test-password-123", is_staff=True)
        self.client.force_login(user)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Student Management Dashboard")
        self.assertEqual(response.context["student_count"], 1)
        self.assertEqual(response.context["course_count"], 1)

    def test_dashboard_requires_staff_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

    def test_student_export_returns_csv(self):
        response = export_students_csv(
            None,
            RequestFactory().get("/admin/"),
            Student.objects.filter(pk=self.student.pk),
        )
        self.assertEqual(response["Content-Type"], "text/csv")
        self.assertIn("Amina Yusuf", response.content.decode())


class AdminCsvExportTests(TestCase):
    def test_csv_formula_prefixes_are_neutralized(self):
        for dangerous in ("=1+1", "+SUM(A1:A2)", "-1+2", "@SUM(A1)", "  =1+1", "\t=1+1"):
            with self.subTest(value=dangerous):
                self.assertEqual(safe_csv_value(dangerous), "'" + dangerous)
        self.assertEqual(safe_csv_value("Amina Yusuf"), "Amina Yusuf")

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
            message="=HYPERLINK(\"https://example.com\",\"click\")",
        )
        response = export_contact_messages_csv(
            None,
            self.factory.get("/admin/"),
            ContactMessage.objects.filter(pk=message.pk),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv")
        self.assertIn("contact-messages.csv", response["Content-Disposition"])
        self.assertIn("'=HYPERLINK", response.content.decode())
