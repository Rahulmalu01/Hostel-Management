from django.contrib import admin

from .models import (
    Student,
    StudentAllocation
)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "student_id",
        "roll_number",
        "user",
        "course",
        "department",
        "year",
        "status",
        "is_active",
    )

    list_filter = (
        "status",
        "year",
        "department",
    )

    search_fields = (
        "student_id",
        "roll_number",
        "user__first_name",
        "user__last_name",
        "course",
    )

    ordering = (
        "student_id",
    )


@admin.register(StudentAllocation)
class StudentAllocationAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "bed",
        "status",
        "allocated_by",
        "allocated_at",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "student__student_id",
    )