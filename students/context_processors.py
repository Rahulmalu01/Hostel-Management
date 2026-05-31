from .models import (
    Student
)


def student_statistics(request):

    return {

        "total_students":
        Student.objects.count(),

        "active_students":
        Student.objects.filter(
            status="ACTIVE"
        ).count(),

    }