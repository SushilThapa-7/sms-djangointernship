from django import forms

from students.forms import INPUT
from .models import Department


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["name", "code", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": INPUT}),
            "code": forms.TextInput(attrs={"class": INPUT}),
            "description": forms.Textarea(attrs={"class": INPUT, "rows": 4}),
        }

    def _check_unique(self, field):
        value = self.cleaned_data[field].strip()
        matches = Department.objects.filter(**{f"{field}__iexact": value})
        if matches.exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError(f"A department with this {field} already exists.")
        return value

    def clean_name(self):
        return self._check_unique("name")

    def clean_code(self):
        return self._check_unique("code")