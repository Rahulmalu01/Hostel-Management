from django.contrib import admin

from .models import (
    Visitor,
    VisitRequest,
    GatePass
)


@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "phone_number",
        "relationship",
        "is_active",
    )

    search_fields = (
        "full_name",
        "phone_number",
        "email",
    )

    list_filter = (
        "relationship",
        "is_active",
    )


@admin.register(VisitRequest)
class VisitRequestAdmin(admin.ModelAdmin):

    list_display = (
        "request_id",
        "student",
        "visitor",
        "visit_date",
        "status",
    )

    search_fields = (
        "request_id",
    )

    list_filter = (
        "status",
        "visit_date",
    )


@admin.register(GatePass)
class GatePassAdmin(admin.ModelAdmin):

    list_display = (
        "gatepass_number",
        "visit_request",
        "check_in_time",
        "check_out_time",
    )

    search_fields = (
        "gatepass_number",
    )