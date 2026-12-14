from django.urls import path
from . import views
app_name = "courses"
urlpatterns = [
# Views and routes are added in Week 2.
    path("", views.course_list, name="course_list"),
    path("create/", views.course_create, name="course_create"),
    path("<int:pk>/", views.course_detail, name="course_detail"),
    path("<int:pk>/edit/", views.course_update, name="course_update"),
    path("<int:pk>/delete/", views.course_delete, name="course_delete"),
    
    path("enrollments/", views.enrollment_list, name="enrollment_list"),
    path("enrollments/create/", views.enrollment_create, name="enrollment_create"),
    path("enrollments/<int:pk>/", views.enrollment_detail, name="enrollment_detail"),
    path("enrollments/<int:pk>/edit/", views.enrollment_update, name="enrollment_update"),
    path("enrollments/<int:pk>/delete/", views.enrollment_delete, name="enrollment_delete"),
    
]