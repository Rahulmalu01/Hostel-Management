from .models import (
    Attendance
)


def attendance_statistics(
    request
):

    return {

        "attendance_total":

        Attendance.objects.count(),

        "attendance_present":

        Attendance.objects.filter(
            status="PRESENT"
        ).count(),

    }