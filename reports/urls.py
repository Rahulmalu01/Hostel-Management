from django.urls import path

from . import views

urlpatterns = [

    # =====================================
    # DASHBOARD
    # =====================================

    path(
        "",
        views.dashboard,
        name="reports_dashboard"
    ),

    # =====================================
    # REPORTS
    # =====================================

    path(
        "occupancy/",
        views.occupancy_report,
        name="occupancy_report"
    ),

    path(
        "students/",
        views.student_report,
        name="student_report"
    ),

    path(
        "fees/",
        views.fee_report,
        name="fee_report"
    ),

    path(
        "attendance/",
        views.attendance_report,
        name="attendance_report"
    ),

    path(
        "complaints/",
        views.complaint_report,
        name="complaint_report"
    ),

    path(
        "visitors/",
        views.visitor_report,
        name="visitor_report"
    ),

    # =====================================
    # EXPORTS
    # =====================================

    path(
        "export/pdf/",
        views.export_pdf,
        name="export_pdf"
    ),

    path(
        "export/excel/",
        views.export_excel,
        name="export_excel"
    ),

]