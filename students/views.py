
# class base view (CBV)
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.db.models.functions import Lower
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView,
)

from .forms import StudentForm, StudentSearchForm
from .models import Student


SORT_OPTIONS = {
    "newest": ["-joined_at", "-id"],
    "oldest": ["joined_at", "id"],
    "roll": ["roll_number", "id"],
}


class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 10

    def get_queryset(self):
        self.form = StudentSearchForm(self.request.GET or None)

        queryset = Student.objects.select_related("department")

        sort = self.request.GET.get("sort", "name")

        if sort not in SORT_OPTIONS and sort not in ("name", "-name"):
            sort = "name"

        if self.form.is_valid():
            data = self.form.cleaned_data

            # Search
            if data["q"]:
                q = data["q"]
                queryset = queryset.filter(
                    Q(full_name__icontains=q)
                    | Q(email__icontains=q)
                    | Q(roll_number__icontains=q)
                )

            # Department filter
            if data["department"]:
                queryset = queryset.filter(
                    department=data["department"]
                )

            # Active / inactive filter
            if data["status"] == "active":
                queryset = queryset.filter(is_active=True)

            elif data["status"] == "inactive":
                queryset = queryset.filter(is_active=False)

        # Preserve your original sorting logic
        if sort == "name":
            queryset = queryset.order_by(Lower("full_name"), "id")

        elif sort == "-name":
            queryset = queryset.order_by(
                Lower("full_name").desc(), "-id"
            )

        else:
            queryset = queryset.order_by(*SORT_OPTIONS[sort])

        self.sort = sort

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        page_obj = context["page_obj"]
        paginator = context["paginator"]

        params = self.request.GET.copy()
        params.pop("page", None)

        qs = params.urlencode()

        context.update(
            form=self.form,
            sort=self.sort,
            total_students=paginator.count,
            querystring=f"{qs}&" if qs else "",
            page_range=list(
                paginator.get_elided_page_range(
                    page_obj.number,
                    on_each_side=2,
                    on_ends=1
                )
            ),
        )

        return context


class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:student_list")
    success_message = "Student %(full_name)s was created successfully."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Add Student"
        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"

    def get_queryset(self):
        return Student.objects.select_related("department")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["enrollments"] = (
            self.object.enrollments
            .select_related("course")
            .order_by("course__title")
        )

        return context


class StudentUpdateView(SuccessMessageMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_message = "Student %(full_name)s was updated successfully."

    def get_success_url(self):
        return reverse_lazy(
            "students:student_detail",
            kwargs={"pk": self.object.pk}
        )
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Edit Student"
        return context


class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    context_object_name = "student"
    success_url = reverse_lazy("students:student_list")

    def form_valid(self, form):
        student_name = self.object.full_name

        messages.success(
            self.request,
            f"Student {student_name} and their enrollments "
            "deleted successfully."
        )

        return super().form_valid(form)
