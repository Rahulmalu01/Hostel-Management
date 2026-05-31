from students.models import Student

from rooms.models import (
    Bed
)

from students.models import (
    StudentAllocation
)

from complaints.models import (
    Complaint
)


def reports_summary(
    request
):

    if not request.user.is_authenticated:

        return {}

    total_students = (
        Student.objects.count()
    )

    total_beds = (
        Bed.objects.count()
    )

    occupied_beds = (
        StudentAllocation.objects.filter(
            status="ACTIVE"
        ).count()
    )

    pending_complaints = (
        Complaint.objects.filter(
            status="OPEN"
        ).count()
    )

    return {

        "report_total_students":
        total_students,

        "report_total_beds":
        total_beds,

        "report_occupied_beds":
        occupied_beds,

        "report_pending_complaints":
        pending_complaints,

    }