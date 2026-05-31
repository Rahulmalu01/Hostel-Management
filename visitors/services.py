from django.utils import timezone

from .models import (
    VisitRequest,
    GatePass
)


class VisitRequestService:

    @staticmethod
    def approve(
        visit_request,
        approved_by
    ):

        visit_request.status = (
            VisitRequest.APPROVED
        )

        visit_request.approved_by = (
            approved_by
        )

        visit_request.approved_at = (
            timezone.now()
        )

        visit_request.save()

        gatepass = GatePass.objects.create(

            gatepass_number=
            f"GP-{GatePass.objects.count()+1:05d}",

            visit_request=visit_request

        )

        return gatepass

    @staticmethod
    def reject(
        visit_request,
        approved_by
    ):

        visit_request.status = (
            VisitRequest.REJECTED
        )

        visit_request.approved_by = (
            approved_by
        )

        visit_request.approved_at = (
            timezone.now()
        )

        visit_request.save()

        return visit_request