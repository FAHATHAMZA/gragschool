from django.contrib import admin
from .models import ContactMessage, StudentRegistration


@admin.register(StudentRegistration)
class StudentRegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "course", "created_at")
    list_filter = ("created_at",)
    search_fields = ("full_name", "email", "phone", "course")
    readonly_fields = ("created_at",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created_at",)
    list_editable = ("is_read",)
