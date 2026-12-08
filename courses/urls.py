from django.urls import path

from courses.views import course_list

app_name = "courses"
urlpatterns = [
# Views and routes are added in Week 2.
path('course_list/', course_list, name='course_list'),
]