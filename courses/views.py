from django.shortcuts import render
from django.db.models import Count
from .models import Course


# Create your views here.



def course_list(request):
    courses = Course.objects.select_related(
        "department"
    ).annotate(
        enrollment_count=Count("enrollments")
    )

    context = {
        "courses": courses,
    }

    return render(request, "courses/course_list.html", context)
