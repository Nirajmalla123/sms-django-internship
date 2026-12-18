from django.db import models
from departments.models import Department

# Create your models here.
class Student(models.Model):
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    roll_number = models.CharField(max_length=30, unique=True)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='students')
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=15, blank=True)
    profile_image = models.ImageField(upload_to="students/", blank=True, null=True)
    joined_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.full_name} ({self.roll_number})"