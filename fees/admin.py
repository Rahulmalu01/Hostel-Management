from django.contrib import admin

from .models import (
    FeeStructure,
    Invoice,
    Payment,
    Receipt
)


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "fee_type",
        "amount",
        "is_active",
    )

    list_filter = (
        "fee_type",
        "is_active",
    )

    search_fields = (
        "name",
    )


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):

    list_display = (
        "invoice_number",
        "student",
        "amount",
        "amount_paid",
        "status",
        "due_date",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "invoice_number",
        "student__student_id",
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "invoice",
        "amount",
        "payment_method",
        "paid_at",
    )

    list_filter = (
        "payment_method",
    )


@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):

    list_display = (
        "receipt_number",
        "payment",
        "generated_at",
    )