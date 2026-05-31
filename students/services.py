from django.utils import timezone

from rooms.models import Bed

from .models import (
    StudentAllocation
)


class StudentAllocationService:

    @staticmethod
    def allocate_student(
        student,
        bed,
        allocated_by,
        remarks=""
    ):

        allocation = StudentAllocation.objects.create(

            student=student,

            bed=bed,

            allocated_by=allocated_by,

            remarks=remarks,
        )

        bed.is_occupied = True

        bed.save()

        return allocation

    @staticmethod
    def vacate_student(
        allocation
    ):

        allocation.status = (
            StudentAllocation.VACATED
        )

        allocation.vacated_at = (
            timezone.now()
        )

        allocation.save()

        bed = allocation.bed

        bed.is_occupied = False

        bed.save()

        return allocation