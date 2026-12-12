from django import forms
from .models import ContactMessage, Course, StudentRegistration


class StudentRegistrationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        course_choices = [("", "Select a course")]
        course_choices.extend(
            (course.name, course.name)
            for course in Course.objects.filter(is_active=True)
        )
        self.fields["course"].widget = forms.Select(
            choices=course_choices,
            attrs={"class": "form-control"},
        )

    class Meta:
        model = StudentRegistration
        fields = ["full_name", "email", "phone", "course"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your Full Name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Your Email"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your Phone Number"}),
            "course": forms.Select(attrs={"class": "form-control"}),
        }


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your Name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Your Email"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 6, "placeholder": "Your message..."}),
        }
