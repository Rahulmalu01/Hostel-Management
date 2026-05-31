from django.urls import path

from . import views

urlpatterns = [

    # ==========================================
    # ATTENDANCE
    # ==========================================

    path(
        "",
        views.attendance_dashboard,
        name="attendance_dashboard"
    ),

    path(
        "records/",
        views.attendance_list,
        name="attendance_list"
    ),

    path(
        "records/create/",
        views.attendance_create,
        name="attendance_create"
    ),

    path(
        "records/<int:pk>/",
        views.attendance_detail,
        name="attendance_detail"
    ),

    path(
        "records/<int:pk>/delete/",
        views.attendance_delete,
        name="attendance_delete"
    ),

    # ==========================================
    # LEAVES
    # ==========================================

    path(
        "leaves/",
        views.leave_list,
        name="leave_list"
    ),

    path(
        "leaves/create/",
        views.leave_create,
        name="leave_create"
    ),

    path(
        "leaves/<int:pk>/",
        views.leave_detail,
        name="leave_detail"
    ),

    path(
        "leaves/<int:pk>/approve/",
        views.leave_approve,
        name="leave_approve"
    ),

    path(
        "leaves/<int:pk>/reject/",
        views.leave_reject,
        name="leave_reject"
    ),

    # ==========================================
    # CHECK IN / OUT
    # ==========================================

    path(
        "checkins/",
        views.checkin_list,
        name="checkin_list"
    ),

    path(
        "checkins/create/",
        views.checkin_create,
        name="checkin_create"
    ),

    path(
        "checkins/<int:pk>/",
        views.checkin_detail,
        name="checkin_detail"
    ),
]