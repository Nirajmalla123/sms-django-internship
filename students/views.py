from django.shortcuts import render,get_object_or_404
from django.db.models import Q

from students.models import Student
from departments.models import Department

# Create your views here.

def student_list(request):
    students = Student.objects.select_related("department")

    # Search filter
    query = request.GET.get("q", "").strip()

    if query:
        students = students.filter(
            Q(full_name__icontains=query) |
            Q(email__icontains=query) |
            Q(roll_number__icontains=query)
        )

    # Department filter
    department_id = request.GET.get("department", "")

    if department_id.isdigit():
        students = students.filter(department_id=department_id)

    # Explicit ordering
    students = students.order_by("full_name")

    # Total matching students
    total_students = students.count()

    departments = Department.objects.order_by("name")

    context = {
        "students": students,
        "total_students": total_students,
        "departments": departments,
        "query": query,
        "selected_department": department_id,
    }

    return render(request, "students/student_list.html", context)





def student_detail(request, student_id):
    student = get_object_or_404(
        Student.objects.select_related("department"),
        pk=student_id
    )

    enrollments = student.enrollments.select_related(
        "course"
    ).order_by("course__title")

    context = {
        "student": student,
        "enrollments": enrollments,
    }

    return render(request, "students/student_detail.html", context)