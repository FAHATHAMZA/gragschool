from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import redirect, render

from .forms import ContactMessageForm, StudentRegistrationForm
from .models import ContactMessage, Course, Student, StudentRegistration


def home(request):
    registration_form = StudentRegistrationForm()
    contact_form = ContactMessageForm()

    if request.method == "POST":
        form_type = request.POST.get("form_type")

        if form_type == "registration":
            registration_form = StudentRegistrationForm(request.POST)
            if registration_form.is_valid():
                registration_form.save()
                messages.success(request, "Your registration request has been received.")
                return redirect("home")
            messages.error(request, "Please correct the errors in the registration form.")

        elif form_type == "contact":
            contact_form = ContactMessageForm(request.POST)
            if contact_form.is_valid():
                contact_form.save()
                messages.success(request, "Your message has been sent successfully.")
                return redirect("home")
            messages.error(request, "Please correct the errors in the contact form.")

    return render(
        request,
        "index.html",
        {
            "registration_form": registration_form,
            "contact_form": contact_form,
            "active_courses": Course.objects.filter(is_active=True),
        },
    )


@staff_member_required
def dashboard(request):
    context = {
        "student_count": Student.objects.count(),
        "active_student_count": Student.objects.filter(is_active=True).count(),
        "course_count": Course.objects.count(),
        "active_course_count": Course.objects.filter(is_active=True).count(),
        "registration_count": StudentRegistration.objects.count(),
        "unread_message_count": ContactMessage.objects.filter(is_read=False).count(),
        "recent_students": Student.objects.select_related("course")[:8],
        "recent_registrations": StudentRegistration.objects.all()[:5],
    }
    return render(request, "school/dashboard.html", context)
