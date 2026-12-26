from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentSearchForm
from .models import Student

ITEMS_PER_PAGE = 10
SORT_OPTIONS = {
    "name": "full_name",
    "-name": "-full_name",
    "newest": "-joined_at",
    "oldest": "joined_at",
    "roll": "roll_number",
}


def student_list_fbv(request):
    form = StudentSearchForm(request.GET or None)
    students = Student.objects.select_related("department")
    sort = "name"

    if form.is_valid():
        data = form.cleaned_data
        if data.get("q"):
            q = data["q"]
            students = students.filter(
                Q(full_name__icontains=q)
                | Q(email__icontains=q)
                | Q(roll_number__icontains=q)
            )
        if data.get("department"):
            students = students.filter(department=data["department"])
        if data.get("status") == "active":
            students = students.filter(is_active=True)
        elif data.get("status") == "inactive":
            students = students.filter(is_active=False)
        sort = data.get("sort") or "name"
        if sort not in SORT_OPTIONS:
            sort = "name"

    students = students.order_by(SORT_OPTIONS[sort], "id")
    paginator = Paginator(students, ITEMS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get("page"))
    page_range = list(
        paginator.get_elided_page_range(page_obj.number, on_each_side=2, on_ends=1)
    )

    params = request.GET.copy()
    params.pop("page", None)
    qs = params.urlencode()

    return render(
        request,
        "students/student_list.html",
        {
            "form": form,
            "students": page_obj,
            "page_obj": page_obj,
            "paginator": paginator,
            "page_range": page_range,
            "total_students": paginator.count,
            "querystring": f"{qs}&" if qs else "",
            "sort": sort,
        },
    )


def student_delete_fbv(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.full_name
        student.delete()
        messages.success(request, f'Student "{name}" and their enrollments were deleted.')
        return redirect("students:list")
    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student, "enrollment_count": student.enrollments.count()},
    )