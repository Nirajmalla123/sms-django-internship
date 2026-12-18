from django import forms
from .models import Course,Enrollment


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

    def clean_code(self):
        code = self.cleaned_data["code"]

        existing_course = Course.objects.filter(code__iexact=code)

        if self.instance.pk:
            existing_course = existing_course.exclude(pk=self.instance.pk)

        if existing_course.exists():
            raise forms.ValidationError(
                "A course with this code already exists."
            )

        return code

        
        




class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ["student", "course", "status"]

        widgets = {
            "student": forms.Select(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "course": forms.Select(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
            "status": forms.Select(attrs={
                "class": "w-full rounded-lg border p-2",
            }),
        }

    def clean_student(self):
        student = self.cleaned_data.get("student")

        if student and not student.is_active:
            raise forms.ValidationError(
                "Inactive students cannot enroll in courses."
            )

        return student
