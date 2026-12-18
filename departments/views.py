from django.shortcuts import render,redirect,get_object_or_404
from django.db.models import Count
from .models import Department


from django.contrib import messages
from django.db.models import ProtectedError

from .forms import DepartmentForm

# Create your views here.

def department_list(request):
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True)
    )

    context = {
        "departments": departments,
    }

    return render(
        request,
        "departments/department_list.html",
        context
    )




def department_create(request):

    values = {
        "name": "",
        "code": "",
        "description": "",
    }

    errors = {}

    if request.method == "POST":

        # 1. Get values and remove extra spaces
        values = {
            "name": request.POST.get("name", "").strip(),
            "code": request.POST.get("code", "").strip(),
            "description": request.POST.get("description", "").strip(),
        }

        name = values["name"]
        code = values["code"]
        description = values["description"]

        # 2. Required field validation
        if not name:
            errors["name"] = "Department name is required."

        if not code:
            errors["code"] = "Department code is required."

        # 3. Maximum length validation
        if len(name) > 100:
            errors["name"] = "Name cannot exceed 100 characters."

        if len(code) > 20:
            errors["code"] = "Code cannot exceed 20 characters."

        # 4. Case-insensitive duplicate validation
        if name and Department.objects.filter(name__iexact=name).exists():
            errors["name"] = "A department with this name already exists."

        if code and Department.objects.filter(code__iexact=code).exists():
            errors["code"] = "A department with this code already exists."

        # 5. Create department if there are no errors
        if not errors:
            Department.objects.create(
                name=name,
                code=code,
                description=description
            )

            return redirect("departments:department_list")

    # 6. Render form with values and errors
    return render(
        request,
        "departments/department_form.html",
        {
            "values": values,
            "errors": errors,
        }
    )




def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        department_name = department.name

        try:
            department.delete()

            messages.success(
                request,
                f"Department {department_name} and its related courses were deleted successfully."
            )

        except ProtectedError:
            messages.error(
                request,
                f"Cannot delete department {department_name} because students are assigned to it."
            )

        return redirect("departments:department_list")

    context = {
        "department": department,
        "student_count": department.students.count(),
        "course_count": department.courses.count(),
    }

    return render(
        request,
        "departments/department_confirm_delete.html",
        context
    )

    
def department_update(request, pk):

    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":

        values = {
            "name": request.POST.get("name", ""),
            "code": request.POST.get("code", ""),
            "description": request.POST.get("description", ""),
        }

        errors = {}

        if not values["name"]:
            errors["name"] = "Department name is required."

        if not values["code"]:
            errors["code"] = "Department code is required."

        if not errors:
            department.name = values["name"]
            department.code = values["code"]
            department.description = values["description"]
            department.save()

            messages.success(request, "Department updated successfully.")
            return redirect("departments:department_list")

    else:
        values = {
            "name": department.name,
            "code": department.code,
            "description": department.description,
        }

        errors = {}

    context = {
        "department": department,
        "values": values,
        "errors": errors,
        "title": "Edit Department",
    }

    return render(request, "departments/department_form.html", context)


def department_detail(request, pk):

    department = get_object_or_404(Department, pk=pk)

    context = {
        "department": department,
        "student_count": department.students.count(),
        "course_count": department.courses.count(),
    }

    return render(
        request,
        "departments/department_detail.html",
        context
    )