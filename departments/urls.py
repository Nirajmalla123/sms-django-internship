from django.urls import path
from departments.views import department_list,department_create
from .views import department_delete, department_detail, department_update


app_name = "departments" # use "students" and "courses" in the other two apps
urlpatterns = [
    path('department_list/', department_list, name='department_list'),
    path("create/", department_create, name="department_create"),
    path('<int:pk>/delete/', department_delete, name='department_delete'),
    path("<int:pk>/edit/", department_update, name="department_update"),
    path("<int:pk>/detail/", department_detail, name="department_detail"),
]
