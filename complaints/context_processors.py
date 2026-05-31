from .models import Complaint


def complaint_statistics(
    request
):

    return {

        "total_complaints":

        Complaint.objects.count(),

        "open_complaints":

        Complaint.objects.filter(
            status="OPEN"
        ).count(),

    }