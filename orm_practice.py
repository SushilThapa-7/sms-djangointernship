"""
ORM practice for Week 2 - SMS Project.
To run individual queries:
python manage.py shell -c "from orm_practice import *; print(b1())"
"""
from django.db import connection
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.test.utils import CaptureQueriesContext
from django.utils import timezone
from datetime import date

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student

def count_queries(func):
    """Helper: returns how many SQL queries func() ran (use for A8 and A9)."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)

# --- BASIC QUERIES ---

def b1():
    """B1: Retrieve all students."""
    return Student.objects.all()

def b2():
    """B2: Retrieve only active students."""
    return Student.objects.filter(is_active=True)

def b3():
    """B3: Retrieve all students in CS department."""
    return Student.objects.filter(department__code__iexact="CS")

def b4():
    """B4: Return all students ordered alphabetically by full name; tie-break with roll number."""
    return Student.objects.order_by("full_name", "roll_number")

def b5():
    """B5: Retrieve students who joined after 1 January of the current year."""
    curr_year = timezone.now().year
    start_date = timezone.make_aware(timezone.datetime(curr_year, 1, 1))
    return Student.objects.filter(joined_at__gt=start_date)

def b6(roll_no="S1001"):
    """B6: Fetch one student by roll number using get(). Handle DoesNotExist."""
    try:
        return Student.objects.get(roll_number=roll_no)
    except Student.DoesNotExist:
        return f"Student with roll number {roll_no} not found."

def b7(search_term="an"):
    """B7: Find students whose full name contains 'an' (case-insensitive)."""
    return Student.objects.filter(full_name__icontains=search_term)

def b8():
    """B8: Retrieve the 5 most recently joined students."""
    return Student.objects.order_by("-joined_at")[:5]


# --- INTERMEDIATE QUERIES ---

def i1():
    """I1: Count the students in each department."""
    return Department.objects.annotate(student_count=Count("students")).values("name", "student_count")

def i2():
    """I2: Retrieve all courses belonging to the CS department."""
    return Course.objects.filter(department__code__iexact="CS")

def i3(course_code="CS101"):
    """I3: Find all students enrolled in one specific course."""
    return Student.objects.filter(enrollments__course__code=course_code).distinct()

def i4():
    """I4: Count the enrollments of every course."""
    return Course.objects.annotate(enrollment_count=Count("enrollments")).values("title", "enrollment_count")

def i5():
    """I5: Retrieve students who have no enrollments."""
    return Student.objects.filter(enrollments__isnull=True)

def i6():
    """I6: Find students who have at least one completed enrollment, without duplicates."""
    return Student.objects.filter(enrollments__status="COMPLETED").distinct()

def i7():
    """I7: Retrieve departments that have no courses."""
    return Department.objects.filter(courses__isnull=True)

def i8():
    """I8: Calculate the total credit hours offered by each department."""
    return Department.objects.annotate(total_credits=Sum("courses__credit_hours")).values("name", "total_credits")


# --- ADVANCED BEGINNER QUERIES ---

def a1():
    """A1: Students who are inactive or belong to MATH department."""
    return Student.objects.filter(Q(is_active=False) | Q(department__code__iexact="MATH"))

def a2():
    """A2: Active students whose name starts with A and who are not in CS."""
    return Student.objects.filter(is_active=True, full_name__istartswith="A").exclude(department__code__iexact="CS")

def a3():
    """A3: Using F(): add 1 credit hour to CS courses, print count, then revert."""
    cs_courses = Course.objects.filter(department__code__iexact="CS")
    updated = cs_courses.update(credit_hours=F("credit_hours") + 1)
    print(f"Updated {updated} courses.")
    # Revert back
    cs_courses.update(credit_hours=F("credit_hours") - 1)
    return updated

def a4():
    """A4: Annotate each course with credits_doubled and order by descending."""
    return Course.objects.annotate(credits_doubled=F("credit_hours") * 2).order_by("-credits_doubled")

def a5():
    """A5: Aggregate credit hours across all courses (count, avg, min, max)."""
    return Course.objects.aggregate(
        count=Count("id"), avg=Avg("credit_hours"), min=Min("credit_hours"), max=Max("credit_hours")
    )

def a6(threshold=3):
    """A6: Find courses that have more than 3 enrollments."""
    return Course.objects.annotate(num_enrollments=Count("enrollments")).filter(num_enrollments__gt=threshold)

def a7():
    """A7: Find top 3 courses by number of enrollments."""
    return Course.objects.annotate(num_enrollments=Count("enrollments")).order_by("-num_enrollments")[:3]

def a8():
    """A8: Using select_related(): list every student's name with department name (1 query)."""
    students = Student.objects.select_related("department")
    for s in students:
        _ = f"{s.full_name} - {s.department.name if s.department else 'No Department'}"
    return students

def a9():
    """A9: Using prefetch_related(): print student and enrolled course titles (<3 queries)."""
    students = Student.objects.prefetch_related("enrollments__course")
    for s in students:
        courses = [e.course.title for e in s.enrollments.all()]
    return students

def a10():
    """A10: Reverse ForeignKey queries using related names."""
    dept = Department.objects.first()
    course = Course.objects.first()
    student = Student.objects.first()
    return {
        "dept_students": dept.students.all() if dept else [],
        "dept_courses": dept.courses.all() if dept else [],
        "course_enrollments": course.enrollments.all() if course else [],
        "student_enrollments": student.enrollments.all() if student else []
    }

def a11():
    """A11: Find students with 2 or more enrollments that are not dropped."""
    return Student.objects.annotate(
        active_enrollment_count=Count("enrollments", filter=~Q(enrollments__status="DROPPED"))
    ).filter(active_enrollment_count__gte=2)

def a12():
    """A12: Average course credit hours per department."""
    return Department.objects.annotate(avg_credits=Avg("courses__credit_hours")).values("name", "avg_credits")