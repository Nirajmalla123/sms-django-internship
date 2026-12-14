from django import forms
from .models import Department


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["name", "code", "description"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "code": forms.TextInput(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full rounded-lg border p-2",
                "rows": 3,
            }),
        }