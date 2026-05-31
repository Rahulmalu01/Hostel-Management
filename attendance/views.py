from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib import messages

from django.utils import timezone

from .models import (
    Attendance,
    LeaveRequest,
    CheckInOut
)

from .forms import (
    AttendanceForm,
    LeaveRequestForm,
    CheckInOutForm
)

from .decorators import (
    attendance_management_required
)
from django.utils import timezone

from .services import (
    LeaveService
)

# =====================================================
# DASHBOARD
# =====================================================

@attendance_management_required
def attendance_dashboard(request):

    today = timezone.now().date()

    present_count = Attendance.objects.filter(
        date=today,
        status=Attendance.PRESENT
    ).count()

    absent_count = Attendance.objects.filter(
        date=today,
        status=Attendance.ABSENT
    ).count()

    leave_count = Attendance.objects.filter(
        date=today,
        status=Attendance.ON_LEAVE
    ).count()

    late_count = Attendance.objects.filter(
        date=today,
        status=Attendance.LATE
    ).count()

    context = {

        "present_count": present_count,
        "absent_count": absent_count,
        "leave_count": leave_count,
        "late_count": late_count,

    }

    return render(
        request,
        "attendance/dashboard.html",
        context
    )


# =====================================================
# ATTENDANCE
# =====================================================

@attendance_management_required
def attendance_list(request):

    attendance_records = Attendance.objects.select_related(
        "student",
        "student__user",
        "marked_by"
    )

    search = request.GET.get("search")

    if search:

        attendance_records = attendance_records.filter(
            student__student_id__icontains=search
        )

    return render(
        request,
        "attendance/attendance_list.html",
        {
            "attendance_records":
            attendance_records
        }
    )


@attendance_management_required
def attendance_create(request):

    if request.method == "POST":

        form = AttendanceForm(
            request.POST
        )

        if form.is_valid():

            attendance = form.save(
                commit=False
            )

            attendance.marked_by = (
                request.user
            )

            attendance.save()

            messages.success(
                request,
                "Attendance marked successfully."
            )

            return redirect(
                "attendance_list"
            )

    else:

        form = AttendanceForm()

    return render(
        request,
        "attendance/attendance_form.html",
        {
            "form": form
        }
    )


@attendance_management_required
def attendance_detail(request, pk):

    attendance = get_object_or_404(
        Attendance.objects.select_related(
            "student",
            "student__user",
            "marked_by"
        ),
        pk=pk
    )

    return render(
        request,
        "attendance/attendance_detail.html",
        {
            "attendance": attendance
        }
    )


@attendance_management_required
def attendance_delete(request, pk):

    attendance = get_object_or_404(
        Attendance,
        pk=pk
    )

    if request.method == "POST":

        attendance.delete()

        messages.success(
            request,
            "Attendance removed."
        )

        return redirect(
            "attendance_list"
        )

    return render(
        request,
        "attendance/attendance_delete.html",
        {
            "object": attendance
        }
    )


# =====================================================
# LEAVE REQUESTS
# =====================================================

@attendance_management_required
def leave_list(request):

    leaves = LeaveRequest.objects.select_related(
        "student",
        "student__user",
        "approved_by"
    )

    return render(
        request,
        "attendance/leave_list.html",
        {
            "leaves": leaves
        }
    )


def leave_create(request):

    if request.method == "POST":

        form = LeaveRequestForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Leave request submitted."
            )

            return redirect(
                "leave_list"
            )

    else:

        form = LeaveRequestForm()

    return render(
        request,
        "attendance/leave_form.html",
        {
            "form": form
        }
    )


@attendance_management_required
def leave_detail(request, pk):

    leave = get_object_or_404(
        LeaveRequest.objects.select_related(
            "student",
            "student__user"
        ),
        pk=pk
    )

    return render(
        request,
        "attendance/leave_detail.html",
        {
            "leave": leave
        }
    )


@attendance_management_required
def leave_approve(request, pk):

    leave = get_object_or_404(
        LeaveRequest,
        pk=pk
    )

    LeaveService.approve_leave(
        leave,
        request.user
    )

    messages.success(
        request,
        "Leave approved."
    )

    return redirect(
        "leave_detail",
        pk=leave.pk
    )


@attendance_management_required
def leave_reject(request, pk):

    leave = get_object_or_404(
        LeaveRequest,
        pk=pk
    )

    LeaveService.reject_leave(
        leave,
        request.user
    )

    messages.success(
        request,
        "Leave rejected."
    )

    return redirect(
        "leave_detail",
        pk=leave.pk
    )


# =====================================================
# CHECK IN / OUT
# =====================================================

@attendance_management_required
def checkin_list(request):

    logs = CheckInOut.objects.select_related(
        "student",
        "student__user"
    )
    today = timezone.now().date()

    outside_count = CheckInOut.objects.filter(
        check_out__isnull=False,
        check_in__isnull=True
    ).count()

    returned_today = CheckInOut.objects.filter(
        check_in__date=today
    ).count()

    today_entries = CheckInOut.objects.filter(
        created_at__date=today
    ).count()

    context = {
        "logs": logs,
        "outside_count": outside_count,
        "returned_today": returned_today,
        "today_entries": today_entries,
    }
    return render(
        request,
        "attendance/checkin_list.html",
        {
            "logs": logs
        }
    )


@attendance_management_required
def checkin_create(request):

    if request.method == "POST":

        form = CheckInOutForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Check-In/Out log created."
            )

            return redirect(
                "checkin_list"
            )

    else:

        form = CheckInOutForm()

    return render(
        request,
        "attendance/checkin_form.html",
        {
            "form": form
        }
    )


@attendance_management_required
def checkin_detail(request, pk):

    log = get_object_or_404(
        CheckInOut.objects.select_related(
            "student",
            "student__user"
        ),
        pk=pk
    )

    return render(
        request,
        "attendance/checkin_detail.html",
        {
            "log": log
        }
    )