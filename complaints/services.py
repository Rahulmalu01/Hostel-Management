from django.utils import timezone

from .models import Complaint


class ComplaintService:

    @staticmethod
    def resolve_complaint(
        complaint,
        notes=""
    ):

        complaint.status = (
            Complaint.RESOLVED
        )

        complaint.resolution_notes = (
            notes
        )

        complaint.resolved_at = (
            timezone.now()
        )

        complaint.save()

        return complaint

    @staticmethod
    def assign_complaint(
        complaint,
        assigned_to
    ):

        complaint.assigned_to = (
            assigned_to
        )

        complaint.status = (
            Complaint.IN_PROGRESS
        )

        complaint.save()

        return complaint