from django.urls import path

from students.views import student_detail, student_list,student_create, student_update
app_name = "students" 
urlpatterns = [
    path('student_list/',student_list, name='student_list'),
    path('student_detail/<int:student_id>/', student_detail, name='student_detail'),
    path("create/", student_create, name="student_create"),
    path("<int:pk>/edit/",student_update, name="student_update"),
    # path('<int:pk>/delete/',student_delete,name='delete'),
]
