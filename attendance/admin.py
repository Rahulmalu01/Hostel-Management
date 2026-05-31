from django.contrib import admin

from .models import (
    Attendance,
    LeaveRequest,
    CheckInOut
)


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "date",
        "status",
        "marked_by",
    )

    list_filter = (
        "status",
        "date",
    )

    search_fields = (
        "student__student_id",
        "student__user__first_name",
        "student__user__last_name",
    )


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "start_date",
        "end_date",
        "status",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "student__student_id",
    )


@admin.register(CheckInOut)
class CheckInOutAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "check_out",
        "check_in",
        "purpose",
    )

    search_fields = (
        "student__student_id",
    )