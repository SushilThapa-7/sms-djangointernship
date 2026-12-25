from django.shortcuts import render, redirect
from django.db.models import Count
from .models import Department

def department_list(request):
    # One optimized query with Count
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True)
    ).order_by("name")
    return render(request, "departments/department_list.html", {"departments": departments})

def department_create(request):
    errors = {}
    values = {}
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        code = request.POST.get("code", "").strip()
        description = request.POST.get("description", "").strip()

        values = {"name": name, "code": code, "description": description}

        if not name:
            errors["name"] = "Department name is required."
        elif len(name) > 100:
            errors["name"] = "Name cannot exceed 100 characters."
        elif Department.objects.filter(name__iexact=name).exists():
            errors["name"] = "A department with this name already exists."

        if not code:
            errors["code"] = "Department code is required."
        elif len(code) > 20:
            errors["code"] = "Code cannot exceed 20 characters."
        elif Department.objects.filter(code__iexact=code).exists():
            errors["code"] = "A department with this code already exists."

        if not errors:
            Department.objects.create(name=name, code=code, description=description)
            return redirect("departments:list")

    return render(request, "departments/department_form.html", {"errors": errors, "values": values})