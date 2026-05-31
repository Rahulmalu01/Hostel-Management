from django.db.models import (
    Count,
    Sum,
    Q
)

from students.models import (
    Student,
    StudentAllocation
)

from rooms.models import (
    Bed,
    Room
)

from complaints.models import (
    Complaint
)

from visitors.models import (
    VisitRequest
)

from attendance.models import (
    Attendance
)

from fees.models import (
    FeeStructure
)


class DashboardReportService:

    @staticmethod
    def get_dashboard_data():

        total_students = (
            Student.objects.count()
        )

        total_rooms = (
            Room.objects.count()
        )

        total_beds = (
            Bed.objects.count()
        )

        occupied_beds = (
            StudentAllocation.objects.filter(
                status="ACTIVE"
            ).count()
        )

        available_beds = (
            total_beds -
            occupied_beds
        )

        pending_complaints = (
            Complaint.objects.filter(
                status="OPEN"
            ).count()
        )

        visitors_today = (
            VisitRequest.objects.filter(
                status="APPROVED"
            ).count()
        )

        return {

            "total_students":
            total_students,

            "total_rooms":
            total_rooms,

            "total_beds":
            total_beds,

            "occupied_beds":
            occupied_beds,

            "available_beds":
            available_beds,

            "pending_complaints":
            pending_complaints,

            "visitors_today":
            visitors_today,

        }


class OccupancyReportService:

    @staticmethod
    def get_report():

        total_beds = Bed.objects.count()

        occupied_beds = StudentAllocation.objects.filter(
            status="ACTIVE"
        ).count()

        occupancy_percentage = 0

        if total_beds:

            occupancy_percentage = round(

                (
                    occupied_beds /
                    total_beds
                ) * 100,

                2

            )

        return {

            "total_beds":
            total_beds,

            "occupied_beds":
            occupied_beds,

            "vacant_beds":
            total_beds - occupied_beds,

            "occupancy_percentage":
            occupancy_percentage,

        }


class StudentReportService:

    @staticmethod
    def get_students():

        return Student.objects.select_related(
            "user"
        )


class AttendanceReportService:

    @staticmethod
    def get_summary():

        total = Attendance.objects.count()

        present = Attendance.objects.filter(
            status="PRESENT"
        ).count()

        absent = Attendance.objects.filter(
            status="ABSENT"
        ).count()

        return {

            "total":
            total,

            "present":
            present,

            "absent":
            absent,

        }


class ComplaintReportService:

    @staticmethod
    def get_summary():

        return Complaint.objects.values(
            "status"
        ).annotate(
            total=Count("id")
        )


class VisitorReportService:

    @staticmethod
    def get_summary():

        return VisitRequest.objects.values(
            "status"
        ).annotate(
            total=Count("id")
        )


class FeeReportService:

    @staticmethod
    def get_summary():

        total_fees = FeeStructure.objects.aggregate(
            total=Sum("amount")
        )

        return total_fees