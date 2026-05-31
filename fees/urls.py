from django.urls import path

from . import views

urlpatterns = [

    # ==========================================
    # FEE STRUCTURES
    # ==========================================

    path(
        "structures/",
        views.fee_structure_list,
        name="fee_structure_list"
    ),

    path(
        "structures/create/",
        views.fee_structure_create,
        name="fee_structure_create"
    ),

    path(
        "structures/<int:pk>/edit/",
        views.fee_structure_update,
        name="fee_structure_update"
    ),

    path(
        "structures/<int:pk>/delete/",
        views.fee_structure_delete,
        name="fee_structure_delete"
    ),

    # ==========================================
    # INVOICES
    # ==========================================

    path(
        "invoices/",
        views.invoice_list,
        name="invoice_list"
    ),

    path(
        "invoices/create/",
        views.invoice_create,
        name="invoice_create"
    ),

    path(
        "invoices/<int:pk>/",
        views.invoice_detail,
        name="invoice_detail"
    ),

    # ==========================================
    # PAYMENTS
    # ==========================================

    path(
        "payments/",
        views.payment_list,
        name="payment_list"
    ),

    path(
        "payments/create/",
        views.payment_create,
        name="payment_create"
    ),

    path(
        "payments/<int:pk>/",
        views.payment_detail,
        name="payment_detail"
    ),

    # ==========================================
    # RECEIPTS
    # ==========================================

    path(
        "receipts/<int:pk>/",
        views.receipt_detail,
        name="receipt_detail"
    ),
]