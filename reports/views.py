from django.shortcuts import render

from django.http import HttpResponse

from .decorators import (
    reports_access_required
)

from .forms import (

    OccupancyReportForm,
    StudentReportForm,
    AttendanceReportForm,
    ComplaintReportForm,
    VisitorReportForm,
    FeeReportForm

)

from .services import (

    DashboardReportService,
    OccupancyReportService,
    StudentReportService,
    AttendanceReportService,
    ComplaintReportService,
    VisitorReportService,
    FeeReportService

)


# =====================================================
# DASHBOARD
# =====================================================

@reports_access_required
def dashboard(request):

    dashboard_data = (
        DashboardReportService
        .get_dashboard_data()
    )

    return render(

        request,

        "reports/dashboard.html",

        dashboard_data

    )


# =====================================================
# OCCUPANCY REPORT
# =====================================================

@reports_access_required
def occupancy_report(request):

    form = OccupancyReportForm(
        request.GET or None
    )

    report = (
        OccupancyReportService
        .get_report()
    )

    context = {

        "form": form,

        "report": report,

    }

    return render(

        request,

        "reports/occupancy_report.html",

        context

    )


# =====================================================
# STUDENT REPORT
# =====================================================

@reports_access_required
def student_report(request):

    form = StudentReportForm(
        request.GET or None
    )

    students = (
        StudentReportService
        .get_students()
    )

    context = {

        "form": form,

        "students": students,

    }

    return render(

        request,

        "reports/student_report.html",

        context

    )


# =====================================================
# ATTENDANCE REPORT
# =====================================================

@reports_access_required
def attendance_report(request):

    form = AttendanceReportForm(
        request.GET or None
    )

    summary = (
        AttendanceReportService
        .get_summary()
    )

    context = {

        "form": form,

        "summary": summary,

    }

    return render(

        request,

        "reports/attendance_report.html",

        context

    )


# =====================================================
# COMPLAINT REPORT
# =====================================================

@reports_access_required
def complaint_report(request):

    form = ComplaintReportForm(
        request.GET or None
    )

    complaints = (
        ComplaintReportService
        .get_summary()
    )

    context = {

        "form": form,

        "complaints": complaints,

    }

    return render(

        request,

        "reports/complaint_report.html",

        context

    )


# =====================================================
# VISITOR REPORT
# =====================================================

@reports_access_required
def visitor_report(request):

    form = VisitorReportForm(
        request.GET or None
    )

    visitors = (
        VisitorReportService
        .get_summary()
    )

    context = {

        "form": form,

        "visitors": visitors,

    }

    return render(

        request,

        "reports/visitor_report.html",

        context

    )


# =====================================================
# FEE REPORT
# =====================================================

@reports_access_required
def fee_report(request):

    form = FeeReportForm(
        request.GET or None
    )

    fees = (
        FeeReportService
        .get_summary()
    )

    context = {

        "form": form,

        "fees": fees,

    }

    return render(

        request,

        "reports/fee_report.html",

        context

    )


# =====================================================
# PDF EXPORT
# =====================================================

@reports_access_required
def export_pdf(request):

    response = HttpResponse(
        content_type="application/pdf"
    )

    response[
        "Content-Disposition"
    ] = (
        'attachment; '
        'filename="report.pdf"'
    )

    response.write(
        b"PDF Report Export"
    )

    return response


# =====================================================
# EXCEL EXPORT
# =====================================================

@reports_access_required
def export_excel(request):

    response = HttpResponse(
        content_type=
        "application/vnd.ms-excel"
    )

    response[
        "Content-Disposition"
    ] = (
        'attachment; '
        'filename="report.xls"'
    )

    response.write(
        b"Excel Report Export"
    )

    return response