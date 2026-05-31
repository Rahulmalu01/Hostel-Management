from django.contrib import admin

from .models import (
    ComplaintCategory,
    Complaint,
    ComplaintFeedback
)


@admin.register(ComplaintCategory)
class ComplaintCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "is_active",
        "created_at",
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "is_active",
    )


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        "complaint_id",
        "student",
        "category",
        "priority",
        "status",
        "assigned_to",
        "created_at",
    )

    list_filter = (
        "priority",
        "status",
        "category",
    )

    search_fields = (
        "complaint_id",
        "title",
        "student__student_id",
    )


@admin.register(ComplaintFeedback)
class ComplaintFeedbackAdmin(admin.ModelAdmin):

    list_display = (
        "complaint",
        "rating",
        "created_at",
    )

    list_filter = (
        "rating",
    )