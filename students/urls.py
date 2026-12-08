from django.urls import path

from students.views import student_detail, student_list
app_name = "students" 
urlpatterns = [
    path('student_list/',student_list, name='student_list'),
    path('student_detail/<int:student_id>/', student_detail, name='student_detail')
]
