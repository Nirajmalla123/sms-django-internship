from django.shortcuts import render,get_object_or_404,redirect
from django.db.models import Q

from students.models import Student
from departments.models import Department

from .forms import StudentSearchForm, StudentForm


from django.contrib import messages

from django.views.decorators.http import require_http_methods

from django.db.models.functions import Lower
from django.core.paginator import Paginator
ITEMS_PER_PAGE = 6

# Create your views here.


def student_list(request):

    form = StudentSearchForm(request.GET or None)

    students = Student.objects.select_related("department")
    sort = request.GET.get("sort", "name")
    # sorting by name

    sort_options = {
        "newest": ["-joined_at", "-id"],
        "oldest": ["joined_at", "id"],
        "roll": ["roll_number", "id"],
    }

    if sort not in sort_options and sort not in ("name", "-name"):
        sort = "name"

    if sort == "name":
        students = students.order_by(Lower("full_name"), "id")

    elif sort == "-name":
        students = students.order_by(Lower("full_name").desc(), "-id")

    else:
        students = students.order_by(*sort_options[sort])

    if form.is_valid():

        # Search by name, email or roll number
        q = form.cleaned_data["q"]

        if q:
            students = students.filter(
                Q(full_name__icontains=q) |
                Q(email__icontains=q) |
                Q(roll_number__icontains=q)
            )

        # Filter by department
        department = form.cleaned_data["department"]

        if department:
            students = students.filter(department=department)

        # Filter by active/inactive status
        status = form.cleaned_data["status"]

        if status == "active":
            students = students.filter(is_active=True)

        elif status == "inactive":
            students = students.filter(is_active=False)


    # Pagination
    paginator = Paginator(students, ITEMS_PER_PAGE)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    page_range = list(
        paginator.get_elided_page_range(
            page_obj.number,
            on_each_side=2,
            on_ends=1
        )
    )

    # Preserve filters and sorting
    params = request.GET.copy()
    params.pop("page", None)

    querystring = params.urlencode()

    context = {
        "students": page_obj,
        "page_obj": page_obj,
        "page_range": page_range,
        "total_students": paginator.count,
        "querystring": f"{querystring}&" if querystring else "",
        "form": form,
        "sort": sort,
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


def student_create(request):

    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            # inside student_create, after form.save():
            student = form.save()
            messages.success(request, f"Student {student.full_name} was created successfully.")
            return redirect("students:student_detail", pk=student.pk)
            return redirect("students:student_list")

    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {
            "form": form,
            "title": "Add Student"
        }
    )



def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect("students:student_detail", student_id=student.pk)

    else:
        form = StudentForm(instance=student)

    context = {
        "form": form,
        "student": student,
        "title": "Edit Student"
    }

    return render(request, "students/student_form.html", context)

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student_name = student.full_name
        student.delete()

        messages.success(
            request,
            f"Student {student_name} and their enrollments deleted successfully."
        )

        return redirect("students:student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )



# @require_http_methods(["GET", "POST"])
# def student_delete(request, pk):
#     student = get_object_or_404(Student, pk=pk)

#     if request.method == "POST":
#         student_name = student.full_name
#         student.delete()

#         messages.success(
#             request,
#             f"Student '{student_name}' deleted successfully."
#         )

#         return redirect("students:student_list")

#     return render(
#         request,
#         "students/student_confirm_delete.html",
#         {"student": student}
#     )