
"""ORM practice for Week 2.

Run one function at a time:
python manage.py shell -c "from orm_practice import *; print(b4())"
"""

from datetime import date

from django.db import connection
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student


def count_queries(func):
    """Helper: returns how many SQL queries func() ran."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)


def b1():
    """B1 - Retrieve all students."""
    print("All students are:")
    return Student.objects.all()

# B1 Output:
# <QuerySet [<Student: ram malla (22)>, <Student: sita (32)>,
# <Student: gita (12)>, <Student: hira (21)>,
# <Student: aaron (54)>, ...]>


def b2():
    """B2 - Retrieve only active students."""
    print("Active students are:")
    return Student.objects.filter(is_active=True)
# B2 Output:
# Active students are:
# <QuerySet [<Student: ram malla (22)>, <Student: sita (32)>, <Student: gita (12)>, .....']>


def b3():
    """B3 - Retrieve all students in the department whose code is CS."""
    print("Students in the CS department are:")
    return Student.objects.filter(department__code="CS")

# B3 Output:
# Students in the CS department are:
# <QuerySet [<Student: mark (7)>, <Student: avishek (55)>, <Student: dinesh (43)>, <Student: harish (5)>]>


def b4():
    """B4 - Return all students ordered alphabetically by full name;
    break ties with roll number."""
    print("Students ordered by full name and roll number are:")
    return Student.objects.order_by("full_name", "roll_number")

# B4 Output:
# Students ordered by full name and roll number are:
# <QuerySet [<Student: ram malla (22)>, <Student: sita (32)>, <Student: gita (12)>, .....']>

def b5():
    """B5 - Retrieve students who joined after 1 January of the current year."""
    print("Students who joined after 1 January of the current year are:")
    current_year = timezone.localdate().year
    return Student.objects.filter(
        joined_at__date__gt=date(current_year, 1, 1)
    )


def b6():
    """B6 - Fetch one student by roll number using get().
    Handle DoesNotExist safely."""
    print("Fetching student by roll number:")
    roll_number = "23"  # Replace with an existing roll number

    try:
        return Student.objects.get(roll_number=roll_number)
    except Student.DoesNotExist:
        return f"No student found with roll number: {roll_number}"


def b7():
    """B7 - Find students whose full name contains a search term
    (case-insensitive)."""
    print("Students whose full name contains 'niraj' are:")
    search_term = "niraj"
    return Student.objects.filter(full_name__icontains=search_term)


def b8():
    """B8 - Retrieve the 5 most recently joined students."""
    print("The 5 most recently joined students are:")
    return list(Student.objects.order_by("-joined_at")[:5])





# INTERMEDIATE QUERIES


def i1():
    """I1 - Count the students in each department, including zero."""
    print("Students in each department are:")
    return Department.objects.annotate(
        student_count=Count("students")
    ).values("name", "student_count")

# I1 Output:
# Students in each department are:
# <QuerySet [{'name': 'Business Administration', 'student_count': 3}, {'name': 'civil', 'student_count': 6}, {'name': 'computer science', 'student_count': 4}, {'name': 'Electrical Engineering', 'student_count': 3}, {'name': 'Mathematics', 'student_count': 5}]>

def i2():
    """I2 - Retrieve all courses belonging to the CS department."""
    print("Courses in the CS department are:")
    return Course.objects.filter(department__code="CS")

# I2 Output:
# Courses in the CS department are:
# <QuerySet [<Course: 343 - Artificial Intelligence>]>


def i3():
    """I3 - Find all students enrolled in one specific course."""
    print("Students enrolled in the specified course are:")
    course_code = "CS101"  # Replace with an existing course code

    return Student.objects.filter(
        enrollments__course__code=course_code
    ).distinct()


def i4():
    """I4 - Count the enrollments of every course, including zero."""
    print("Enrollments in each course are:")
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).values("title", "enrollment_count")


def i5():
    """I5 - Retrieve students who have no enrollments."""
    print("Students who have no enrollments are:")
    return Student.objects.filter(enrollments__isnull=True)


def i6():
    """I6 - Find students who have at least one completed enrollment."""
    print("Students who have at least one completed enrollment are:")
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED
    ).distinct()


def i7():
    """I7 - Retrieve departments that have no courses."""
    print("Departments that have no courses are:")
    return Department.objects.filter(courses__isnull=True)


def i8():
    """I8 - Calculate total credit hours offered by each department."""
    print("Total credit hours offered by each department are:")
    return Department.objects.annotate(
        total_credit_hours=Sum("courses__credit_hours", default=0)
    ).values("name", "total_credit_hours")





# ADVANCED BEGINNER QUERIES


def a1():
    """A1 - Students who are inactive or belong to department MATH."""
    print("Students who are inactive or belong to department MATH are:")
    return Student.objects.filter(
        Q(is_active=False) | Q(department__code="MATH")
    )


def a2():
    """A2 - Active students whose name starts with A
    and who are not in CS."""
    print("Active students whose name starts with A and who are not in CS are:")
    return Student.objects.filter(
        Q(is_active=True),
        Q(full_name__istartswith="A"),
        ~Q(department__code="CS")
    )


def a3():
    """A3 - Add 1 credit hour to every CS course using F()
    in one UPDATE query, then revert the change."""
    print("Adding 1 credit hour to every CS course and then reverting the change.")
    cs_courses = Course.objects.filter(department__code="CS")

    updated_count = cs_courses.update(
        credit_hours=F("credit_hours") + 1
    )

    # Revert the changes
    cs_courses.update(
        credit_hours=F("credit_hours") - 1
    )

    return updated_count


def a4():
    """A4 - Annotate each course with credits_doubled
    and order by it descending."""
    print("Courses annotated with credits_doubled and ordered descending are:")
    return Course.objects.annotate(
        credits_doubled=F("credit_hours") * 2
    ).order_by("-credits_doubled")


def a5():
    """A5 - Return count, average, minimum and maximum
    of credit_hours over all courses."""
    print("Count, average, minimum and maximum of credit_hours over all courses are:")
    return Course.objects.aggregate(
        total_count=Count("id"),
        average=Avg("credit_hours"),
        minimum=Min("credit_hours"),
        maximum=Max("credit_hours")
    )


def a6():
    """A6 - Find courses that have more than 3 enrollments."""
    print("Courses that have more than 3 enrollments are:")
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).filter(enrollment_count__gt=3)
    
# a6 output:
# Courses that have more than 3 enrollments are:
# <QuerySet [<Course: 454 - Introduction to Programming>, <Course: 834 - Web Development>, <Course: 3434 - dsa>, <Course: 236 - project management>]>


def a7():
    """A7 - Find the top 3 courses by number of enrollments."""
    print("Top 3 courses by number of enrollments are:")
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).order_by("-enrollment_count")[:3]

# a7 output:
# Top 3 courses by number of enrollments are:
# <QuerySet [<Course: 3434 - dsa>, <Course: 834 - Web Development>, <Course: 454 - Introduction to Programming>]>

# A8 - Using select_related() (1 query)
def a8():
    """A8 - Using select_related(), list every student's name with the department name."""
    return Student.objects.select_related(
        "department"
    ).values_list("full_name", "department__name")


# A9 - Using prefetch_related() (maximum 3 queries)
def a9():
    """A9 - Using prefetch_related(), print every student's enrolled course titles."""
    return Student.objects.prefetch_related("enrollments__course")


# A10 - Reverse ForeignKey queries
def a10():
    """A10 - Get students and courses from a Department,
    enrollments from a Course, and enrollments from a Student."""

    department = Department.objects.first()
    course = Course.objects.first()
    student = Student.objects.first()

    return {
        "department_students": department.students.all() if department else Student.objects.none(),
        "department_courses": department.courses.all() if department else Course.objects.none(),
        "course_enrollments": course.enrollments.all() if course else Enrollment.objects.none(),
        "student_enrollments": student.enrollments.all() if student else Enrollment.objects.none(),
    }


# A11 - Students with at least 2 non-dropped enrollments
def a11():
    """A11 - Find students with 2 or more enrollments that are not dropped."""
    return Student.objects.annotate(
        active_enrollment_count=Count(
            "enrollments",
            filter=~Q(enrollments__status=Enrollment.Status.DROPPED)
        )
    ).filter(active_enrollment_count__gte=2)


# A12 - Average course credit hours per department
def a12():
    """A12 - Calculate average course credit hours per department."""
    return Course.objects.values(
        "department__name"
    ).annotate(
        average_credit_hours=Avg("credit_hours")
    )


# Helper function for A8 and A9
def count_queries(func):
    """Count the number of SQL queries executed by a function."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)