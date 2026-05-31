from django.urls import path

from . import views

urlpatterns = [

    # =====================================
    # DASHBOARD
    # =====================================

    path(
        "",
        views.dashboard,
        name="notification_dashboard"
    ),

    # =====================================
    # NOTIFICATIONS
    # =====================================

    path(
        "list/",
        views.notification_list,
        name="notification_list"
    ),

    path(
        "<int:pk>/",
        views.notification_detail,
        name="notification_detail"
    ),

    path(
        "<int:pk>/read/",
        views.mark_as_read,
        name="mark_notification_read"
    ),

    path(
        "mark-all-read/",
        views.mark_all_read,
        name="mark_all_notifications_read"
    ),

    # =====================================
    # ANNOUNCEMENTS
    # =====================================

    path(
        "announcements/",
        views.announcement_list,
        name="announcement_list"
    ),

    path(
        "announcements/create/",
        views.announcement_create,
        name="announcement_create"
    ),

    path(
        "announcements/<int:pk>/",
        views.announcement_detail,
        name="announcement_detail"
    ),

    path(
        "announcements/<int:pk>/edit/",
        views.announcement_update,
        name="announcement_update"
    ),

    path(
        "announcements/<int:pk>/delete/",
        views.announcement_delete,
        name="announcement_delete"
    ),

]