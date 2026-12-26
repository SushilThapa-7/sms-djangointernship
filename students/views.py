from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Student
from .forms import StudentSearchForm, StudentForm

def student_list(request):
    form = StudentSearchForm(request.GET or None)
    students = Student.objects.select_related("department")

    if form.is_valid():
        q = form.cleaned_data.get("q")
        dept = form.cleaned_data.get("department")
        status = form.cleaned_data.get("status")

        if q:
            students = students.filter(
                Q(full_name__icontains=q) | Q(email__icontains=q) | Q(roll_number__icontains=q)
            )
        if dept:
            students = students.filter(department=dept)
        if status:
            is_active = True if status == "active" else False
            students = students.filter(is_active=is_active)

    sort = form.cleaned_data.get("sort") if form.is_bound and form.is_valid() else ""
    ordering = {
        "name": "full_name",
        "-name": "-full_name",
        "newest": "-joined_at",
        "oldest": "joined_at",
        "roll": "roll_number",
    }
    students = students.order_by(ordering.get(sort, "full_name"))
    context = {
        "students": students,
        "total_students": students.count(),
        "form": form,
    }
    return render(request, "students/student_list.html", context)

def student_detail(request, pk):
    student = get_object_or_404(Student.objects.select_related("department"), pk=pk)
    enrollments = student.enrollments.select_related("course").order_by("-enrolled_at")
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
            return redirect("students:list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form, "title": "Add Student"})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect("students:detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)
    context = {"form": form, "student": student, "title": "Edit Student"}
    return render(request, "students/student_form.html", context)
def student_delete(request, pk):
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