import csv

from django.contrib import admin
from django.http import HttpResponse

from .models import ContactMessage, Course, Student, StudentRegistration


def safe_csv_value(value):
    """Neutralize spreadsheet formulas in untrusted text fields."""
    if isinstance(value, str) and value.lstrip(" \t\r\n")[:1] in {"=", "+", "-", "@", "\t", "\r"}:
        return "'" + value
    return value


@admin.action(description="Export selected students as CSV")
def export_students_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="students.csv"'
    writer = csv.writer(response)
    writer.writerow(["Admission number", "Full name", "Email", "Phone", "Course", "Enrolled at", "Active"])
    for student in queryset.select_related("course"):
        writer.writerow([
            safe_csv_value(student.admission_number),
            safe_csv_value(student.full_name),
            safe_csv_value(student.email),
            safe_csv_value(student.phone),
            safe_csv_value(student.course.name),
            student.enrolled_at.isoformat(),
            "Yes" if student.is_active else "No",
        ])
    return response


@admin.action(description="Export selected registrations as CSV")
def export_registrations_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="student-registrations.csv"'
    writer = csv.writer(response)
    writer.writerow(["Full name", "Email", "Phone", "Course", "Submitted at"])
    for registration in queryset:
        writer.writerow([
            safe_csv_value(registration.full_name),
            safe_csv_value(registration.email),
            safe_csv_value(registration.phone),
            safe_csv_value(registration.course),
            registration.created_at.isoformat(),
        ])
    return response


@admin.action(description="Export selected contact messages as CSV")
def export_contact_messages_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="contact-messages.csv"'
    writer = csv.writer(response)
    writer.writerow(["Name", "Email", "Message", "Submitted at", "Read"])
    for message in queryset:
        writer.writerow([
            safe_csv_value(message.name),
            safe_csv_value(message.email),
            safe_csv_value(message.message),
            message.created_at.isoformat(),
            "Yes" if message.is_read else "No",
        ])
    return response


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "duration", "fee", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "code")
    readonly_fields = ("created_at",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("admission_number", "full_name", "course", "email", "phone", "is_active")
    list_filter = ("course", "is_active", "enrolled_at")
    search_fields = ("admission_number", "full_name", "email", "phone")
    readonly_fields = ("enrolled_at",)
    actions = (export_students_csv,)


@admin.register(StudentRegistration)
class StudentRegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "course", "created_at")
    list_filter = ("created_at", "course")
    search_fields = ("full_name", "email", "phone", "course")
    readonly_fields = ("created_at",)
    actions = (export_registrations_csv,)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created_at",)
    list_editable = ("is_read",)
    actions = (export_contact_messages_csv,)
