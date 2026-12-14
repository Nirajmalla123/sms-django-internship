from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import Course


from django.contrib import messages
from .forms import CourseForm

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

# # Course List
# def course_list(request):
#     courses = Course.objects.select_related("department").all()

#     context = {
#         "courses": courses,
#     }

#     return render(request, "courses/course_list.html", context)


# Course Create
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Course created successfully.")
            return redirect("courses:course_list")

    else:
        form = CourseForm()

    return render(request, "courses/course_form.html", {
        "form": form,
        "title": "Add Course",
    })


# Course Detail
def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.select_related("department"),
        pk=pk
    )

    return render(request, "courses/course_detail.html", {
        "course": course,
    })


# Course Update
def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully.")
            return redirect("courses:course_list")

    else:
        form = CourseForm(instance=course)

    return render(request, "courses/course_form.html", {
        "form": form,
        "course": course,
        "title": "Edit Course",
    })


# Course Delete
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        course_name = course.title
        course.delete()

        messages.success(
            request,
            f"Course {course_name} deleted successfully."
        )

        return redirect("courses:course_list")

    return render(request, "courses/course_confirm_delete.html", {
        "course": course,
    })