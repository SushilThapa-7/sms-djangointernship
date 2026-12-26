from django import forms

from students.forms import INPUT
from students.models import Student
from .models import Course, Enrollment


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "code", "department", "credit_hours", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"class": INPUT}),
            "code": forms.TextInput(attrs={"class": INPUT}),
            "department": forms.Select(attrs={"class": INPUT}),
            "credit_hours": forms.NumberInput(attrs={"class": INPUT, "min": 1, "max": 6}),
            "description": forms.Textarea(attrs={"class": INPUT, "rows": 4}),
        }

    def clean_code(self):
        code = self.cleaned_data["code"].strip()
        matches = Course.objects.filter(code__iexact=code)
        if matches.exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("A course with this code already exists.")
        return code

    def clean_credit_hours(self):
        hours = self.cleaned_data["credit_hours"]
        if not 1 <= hours <= 6:
            raise forms.ValidationError("Credit hours must be between 1 and 6.")
        return hours


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ["student", "course", "status"]
        widgets = {
            "student": forms.Select(attrs={"class": INPUT}),
            "course": forms.Select(attrs={"class": INPUT}),
            "status": forms.Select(attrs={"class": INPUT}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["student"].queryset = Student.objects.filter(is_active=True).order_by("full_name")