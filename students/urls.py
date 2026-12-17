# from django.urls import path

# from students.views import student_delete, student_detail, student_list,student_create, student_update
# app_name = "students" 
# urlpatterns = [
#     path('',student_list, name='student_list'),
#     path('student_detail/<int:student_id>/', student_detail, name='student_detail'),
#     path("create/", student_create, name="student_create"),
#     path("<int:pk>/edit/",student_update, name="student_update"),
#     path("student_delete/<int:pk>/",student_delete, name="student_delete"),
#     # path('<int:pk>/delete/',student_delete,name='delete'),
# ]

from django.urls import path
from . import views

app_name = "students"

urlpatterns = [
path("student_list/", views.StudentListView.as_view(), name="student_list"),
path("create/", views.StudentCreateView.as_view(), name="student_create"),
path("<int:pk>/", views.StudentDetailView.as_view(), name="student_detail"),
path("<int:pk>/edit/", views.StudentUpdateView.as_view(), name="student_update"),
path("<int:pk>/delete/", views.StudentDeleteView.as_view(), name="student_delete"),
]