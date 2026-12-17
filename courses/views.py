from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from .models import Course, Enrollment


from django.contrib import messages


from django.db import IntegrityError
from .forms import CourseForm, EnrollmentForm

from departments.models import Department
from django.core.paginator import Paginator
ITEMS_PER_PAGE = 3
ENROLLMENT_ITEMS_PER_PAGE = 10

from django.db.models.functions import Lower

# Create your views here.



# def course_list(request):


#     context = {
#         "courses": courses,
#     }

#     return render(request, "courses/course_list.html", context)






def course_list(request):

  
    # 1. Get all courses and count enrollments
  
    courses = Course.objects.select_related("department").annotate(
        enrollment_count=Count("enrollments") )

    # 2. Search by course title or course code
    
    q = request.GET.get("q", "").strip()

    if q:
        courses = courses.filter(
            Q(title__icontains=q) |
            Q(code__icontains=q)
        )

    # 3. Filter courses by department
    
    department = request.GET.get("department", "")

    if department:
        courses = courses.filter(department_id=department)

    # 4. Course sorting options (whitelist)
    
    sort_options = {
        "title": ["title", "id"],
        "code": ["code", "id"],
        "credits": ["credit_hours", "id"],
        "newest": ["-created_at", "-id"],
        "popular": ["-enrollment_count", "id"],
    }

    # 5. Get and validate sorting parameter
    
    sort = request.GET.get("sort", "title")

    if sort not in sort_options:
        sort = "title"

    courses = courses.order_by(*sort_options[sort])
    
    
        # 7. Pagination
    paginator = Paginator(courses, ITEMS_PER_PAGE)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    page_range = list(
        paginator.get_elided_page_range(
            page_obj.number,
            on_each_side=2,
            on_ends=1
        )
    )

    # 8. Preserve search, department and sorting parameters
    params = request.GET.copy()
    params.pop("page", None)

    querystring = params.urlencode()
    
    
    # 6. Prepare template contex
    
    context = {
        "courses": page_obj,
        "page_obj": page_obj,
        "page_range": page_range,
        "total_courses": paginator.count,
        "querystring": f"{querystring}&" if querystring else "",
        "q": q,
        "department": department,
        "sort": sort,
        "departments": Department.objects.all(),
    }

    return render(request, "courses/course_list.html", context)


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
    
    


    
    
    
    
    
    
    
    # Enrollment List

def enrollment_list(request):

    # 1. Get all enrollments
    enrollments = Enrollment.objects.select_related(
        "student", "course"
    )

    # 2. Search
    q = request.GET.get("q", "").strip()

    if q:
        enrollments = enrollments.filter(
            Q(student__full_name__icontains=q) |
            Q(student__roll_number__icontains=q) |
            Q(course__title__icontains=q) |
            Q(course__code__icontains=q)
        )

    # 3. Filter by status
    status = request.GET.get("status", "")

    if status:
        enrollments = enrollments.filter(status=status)

    # 4. Sorting
    sort = request.GET.get("sort", "newest")

    if sort == "student":
        enrollments = enrollments.order_by(
            Lower("student__full_name"), "id"
        )

    elif sort == "-student":
        enrollments = enrollments.order_by(
            Lower("student__full_name").desc(), "id"
        )

    elif sort == "course":
        enrollments = enrollments.order_by(
            Lower("course__title"), "id"
        )

    elif sort == "-course":
        enrollments = enrollments.order_by(
            Lower("course__title").desc(), "id"
        )

    elif sort == "oldest":
        enrollments = enrollments.order_by("enrolled_at", "id")

    elif sort == "status":
        enrollments = enrollments.order_by("status", "id")

    else:
        sort = "newest"
        enrollments = enrollments.order_by("-enrolled_at", "-id")

    # 5. Pagination
    paginator = Paginator(enrollments, ENROLLMENT_ITEMS_PER_PAGE)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    page_range = list(
        paginator.get_elided_page_range(
            page_obj.number,
            on_each_side=2,
            on_ends=1
        )
    )

    # 6. Preserve search, status and sorting parameters
    params = request.GET.copy()
    params.pop("page", None)

    querystring = params.urlencode()

    # 7. Prepare template context
    context = {
        "enrollments": page_obj,
        "page_obj": page_obj,
        "page_range": page_range,
        "total_enrollments": paginator.count,
        "querystring": f"{querystring}&" if querystring else "",
        "q": q,
        "status": status,
        "sort": sort,
    }

    return render(request, "courses/enrollment_list.html", context)


# Enrollment Create
def enrollment_create(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)

        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Enrollment created successfully.")
                return redirect("courses:enrollment_list")

            except IntegrityError:
                form.add_error(None, "This student is already enrolled in this course.")

    else:
        form = EnrollmentForm()

    return render(request, "courses/enrollment_form.html", {
        "form": form,
        "title": "Add Enrollment",
    })


# Enrollment Detail
def enrollment_detail(request, pk):
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("student", "course"),
        pk=pk
    )

    return render(request, "courses/enrollment_detail.html", {
        "enrollment": enrollment,
    })


# Enrollment Update
def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)

    if request.method == "POST":
        form = EnrollmentForm(request.POST, instance=enrollment)

        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Enrollment updated successfully.")
                return redirect("courses:enrollment_list")

            except IntegrityError:
                form.add_error(None, "This student is already enrolled in this course.")

    else:
        form = EnrollmentForm(instance=enrollment)

    return render(request, "courses/enrollment_form.html", {
        "form": form,
        "enrollment": enrollment,
        "title": "Edit Enrollment",
    })


# Enrollment Delete
def enrollment_delete(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)

    if request.method == "POST":
        enrollment.delete()

        messages.success(request, "Enrollment deleted successfully.")
        return redirect("courses:enrollment_list")

    return render(request, "courses/enrollment_confirm_delete.html", {
        "enrollment": enrollment,
    })