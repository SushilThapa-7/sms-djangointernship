from django import forms
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from departments.models import Department
from students.models import Student
from .models import Course, Enrollment

INPUT = (
    "block w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm "
    "text-slate-900 shadow-sm focus:border-indigo-500 focus:outline-none focus:ring-2 focus:ring-indigo-200"
)


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "code", "department", "credit_hours"]
        widgets = {
            "title": forms.TextInput(attrs={"class": INPUT}),
            "code": forms.TextInput(attrs={"class": INPUT}),
            "department": forms.Select(attrs={"class": INPUT}),
            "credit_hours": forms.NumberInput(attrs={"class": INPUT, "min": 1, "max": 6}),
        }

    def clean_code(self):
        code = self.cleaned_data["code"].strip().upper()
        qs = Course.objects.filter(code__iexact=code)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("A course with this code already exists.")
        return code

    def clean_credit_hours(self):
        credits = self.cleaned_data["credit_hours"]
        if credits is None or not (1 <= credits <= 6):
            raise forms.ValidationError("Credit hours must be between 1 and 6.")
        return credits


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
        active_students = Student.objects.filter(is_active=True).order_by("full_name", "id")
        if self.instance and self.instance.pk and self.instance.student_id:
            active_students = (active_students | Student.objects.filter(pk=self.instance.student_id)).distinct()
        self.fields["student"].queryset = active_students
        self.fields["course"].queryset = Course.objects.select_related("department").order_by("code", "id")

    def clean(self):
        cleaned_data = super().clean()
        student = cleaned_data.get("student")
        course = cleaned_data.get("course")
        if student and course:
            qs = Enrollment.objects.filter(student=student, course=course)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise ValidationError("This student is already enrolled in this course.")
        return cleaned_data

    def save(self, commit=True):
        try:
            return super().save(commit=commit)
        except IntegrityError:
            self.add_error(None, "Duplicate enrollment is not allowed.")
            raise