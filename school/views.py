from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactMessageForm, StudentRegistrationForm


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
        },
    )
