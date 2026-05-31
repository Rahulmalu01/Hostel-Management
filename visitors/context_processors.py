from .models import (
    Visitor,
    VisitRequest
)


def visitor_statistics(
    request
):

    return {

        "visitor_count":

        Visitor.objects.count(),

        "pending_visit_requests":

        VisitRequest.objects.filter(
            status="PENDING"
        ).count(),

    }