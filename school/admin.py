import csv

from django.contrib import admin
from django.http import HttpResponse

from .models import ContactMessage, StudentRegistration


@admin.action(description="Export selected registrations as CSV")
def export_registrations_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="student-registrations.csv"'
    writer = csv.writer(response)
    writer.writerow(["Full name", "Email", "Phone", "Course", "Submitted at"])
    for registration in queryset:
        writer.writerow([
            registration.full_name,
            registration.email,
            registration.phone,
            registration.course,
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
            message.name,
            message.email,
            message.message,
            message.created_at.isoformat(),
            "Yes" if message.is_read else "No",
        ])
    return response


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
