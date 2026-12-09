from django.urls import path
from departments.views import department_list,department_create
app_name = "departments" # use "students" and "courses" in the other two apps
urlpatterns = [
    path('department_list/', department_list, name='department_list'),
    path("create/", department_create, name="department_create"),
]