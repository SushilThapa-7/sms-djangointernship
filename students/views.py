from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import StudentForm, StudentSearchForm
from .models import Student

SORT_OPTIONS = {
    "name": "full_name",
    "-name": "-full_name",
    "newest": "-joined_at",
    "oldest": "joined_at",
    "roll": "roll_number",
}


class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 10

    def get_queryset(self):
        self.form = StudentSearchForm(self.request.GET or None)
        queryset = Student.objects.select_related("department")
        self.sort = "name"

        if self.form.is_valid():
            data = self.form.cleaned_data
            if data.get("q"):
                q = data["q"]
                queryset = queryset.filter(
                    Q(full_name__icontains=q)
                    | Q(email__icontains=q)
                    | Q(roll_number__icontains=q)
                )
            if data.get("department"):
                queryset = queryset.filter(department=data["department"])
            if data.get("status") == "active":
                queryset = queryset.filter(is_active=True)
            elif data.get("status") == "inactive":
                queryset = queryset.filter(is_active=False)
            sort = data.get("sort") or "name"
            if sort in SORT_OPTIONS:
                self.sort = sort

        return queryset.order_by(SORT_OPTIONS[self.sort], "id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        paginator = context["paginator"]
        page_obj = context["page_obj"]

        params = self.request.GET.copy()
        params.pop("page", None)
        qs = params.urlencode()

        context.update(
            form=getattr(self, "form", StudentSearchForm()),
            sort=getattr(self, "sort", "name"),
            total_students=paginator.count,
            querystring=f"{qs}&" if qs else "",
            page_range=list(
                paginator.get_elided_page_range(page_obj.number, on_each_side=2, on_ends=1)
            ),
        )
        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"

    def get_queryset(self):
        return Student.objects.select_related("department")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["enrollments"] = self.object.enrollments.select_related("course").order_by("-enrolled_at", "-id")
        return context


class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")
    success_message = "Student %(full_name)s was created successfully."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Add Student"
        return context


class StudentUpdateView(SuccessMessageMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_message = "Student %(full_name)s was updated successfully."

    def get_success_url(self):
        return reverse_lazy("students:detail", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Edit Student"
        return context


class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    context_object_name = "student"
    success_url = reverse_lazy("students:list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["enrollment_count"] = self.object.enrollments.count()
        return context

    def form_valid(self, form):
        name = self.object.full_name
        response = super().form_valid(form)
        messages.success(self.request, f'Student "{name}" and their enrollments were deleted.')
        return response