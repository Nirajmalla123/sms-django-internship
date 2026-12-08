from django.urls import path

from students.views import student_list
app_name = "students" 
urlpatterns = [
    path('student_list/',student_list, name='student_list'),
]

