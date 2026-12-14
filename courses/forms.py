from django import forms
from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = [
            "title",
            "code",
            "department",
            "description",
            "credit_hours",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "code": forms.TextInput(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "department": forms.Select(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full rounded-lg border p-2",
                "rows": 3,
            }),
            "credit_hours": forms.NumberInput(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
        }