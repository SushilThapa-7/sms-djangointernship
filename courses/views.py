from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from departments.models import Department
from .forms import CourseForm, EnrollmentForm
from .models import Course, Enrollment

COURSE_ITEMS_PER_PAGE = 10
COURSE_SORT_OPTIONS = {
    "title": "title",
    "code": "code",
    "credits": "credit_hours",
    "newest": "-id",
    "popular": "-enrollment_count",
}


def course_list(request):
    q = request.GET.get("q", "").strip()
    dept_id = request.GET.get("department", "").strip()
    sort = request.GET.get("sort", "title").strip()
    if sort not in COURSE_SORT_OPTIONS:
        sort = "title"

    courses = Course.objects.select_related("department").annotate(enrollment_count=Count("enrollments"))
    if q:
        courses = courses.filter(Q(title__icontains=q) | Q(code__icontains=q))
    if dept_id.isdigit():
        courses = courses.filter(department_id=int(dept_id))

    courses = courses.order_by(COURSE_SORT_OPTIONS[sort], "id")

    paginator = Paginator(courses, COURSE_ITEMS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get("page"))
    page_range = list(paginator.get_elided_page_range(page_obj.number, on_each_side=2, on_ends=1))

    params = request.GET.copy()
    params.pop("page", None)
    qs = params.urlencode()

    return render(
        request,
        "courses/course_list.html",
        {
            "courses": page_obj,
            "page_obj": page_obj,
            "page_range": page_range,
            "querystring": f"{qs}&" if qs else "",
            "departments": Department.objects.order_by("name"),
            "q": q,
            "selected_department": dept_id,
            "sort": sort,
        },
    )


def course_detail(request, pk):
    course = get_object_or_404(Course.objects.select_related("department"), pk=pk)
    enrollments = course.enrollments.select_related("student", "student__department").order_by("-enrolled_at", "-id")
    return render(
        request,
        "courses/course_detail.html",
        {"course": course, "enrollments": enrollments},
    )


def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Course "{course.title}" was created.')
            return redirect("courses:detail", pk=course.pk)
    else:
        form = CourseForm()
    return render(request, "courses/course_form.html", {"form": form, "title": "Add Course"})


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Course "{course.title}" was updated.')
            return redirect("courses:detail", pk=course.pk)
    else:
        form = CourseForm(instance=course)
    return render(
        request,
        "courses/course_form.html",
        {"form": form, "course": course, "title": "Edit Course"},
    )


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        title = course.title
        course.delete()
        messages.success(request, f'Course "{title}" and its enrollments were deleted.')
        return redirect("courses:list")
    return render(
        request,
        "courses/course_confirm_delete.html",
        {"course": course, "enrollment_count": course.enrollments.count()},
    )


def enrollment_list(request):
    enrollments = (
        Enrollment.objects.select_related("student", "course", "course__department")
        .order_by("-enrolled_at", "-id")
    )
    return render(request, "courses/enrollment_list.html", {"enrollments": enrollments})


def enrollment_create(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save()
            messages.success(
                request,
                f"Enrolled {enrollment.student.full_name} in {enrollment.course.code}.",
            )
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm()
    return render(request, "courses/enrollment_form.html", {"form": form, "title": "Add Enrollment"})


def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment.objects.select_related("student", "course"), pk=pk)
    if request.method == "POST":
        form = EnrollmentForm(request.POST, instance=enrollment)
        if form.is_valid():
            enrollment = form.save()
            messages.success(request, "Enrollment updated.")
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm(instance=enrollment)
    return render(
        request,
        "courses/enrollment_form.html",
        {"form": form, "enrollment": enrollment, "title": "Edit Enrollment"},
    )


def enrollment_delete(request, pk):
    enrollment = get_object_or_404(Enrollment.objects.select_related("student", "course"), pk=pk)
    if request.method == "POST":
        enrollment.delete()
        messages.success(request, "Enrollment removed.")
        return redirect("courses:enrollment_list")
    return render(request, "courses/enrollment_confirm_delete.html", {"enrollment": enrollment})