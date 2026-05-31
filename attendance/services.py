from django.utils import timezone

from .models import (
    LeaveRequest
)


class LeaveService:

    @staticmethod
    def approve_leave(
        leave,
        approved_by
    ):

        leave.status = (
            LeaveRequest.APPROVED
        )

        leave.approved_by = (
            approved_by
        )

        leave.approved_at = (
            timezone.now()
        )

        leave.save()

        return leave

    @staticmethod
    def reject_leave(
        leave,
        approved_by
    ):

        leave.status = (
            LeaveRequest.REJECTED
        )

        leave.approved_by = (
            approved_by
        )

        leave.approved_at = (
            timezone.now()
        )

        leave.save()

        return leave