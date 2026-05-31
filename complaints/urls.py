from django.urls import path

from . import views

urlpatterns = [

    # ==========================================
    # DASHBOARD
    # ==========================================

    path(
        "",
        views.dashboard,
        name="complaint_dashboard"
    ),

    # ==========================================
    # CATEGORIES
    # ==========================================

    path(
        "categories/",
        views.category_list,
        name="category_list"
    ),

    path(
        "categories/create/",
        views.category_create,
        name="category_create"
    ),

    path(
        "categories/<int:pk>/edit/",
        views.category_update,
        name="category_update"
    ),

    path(
        "categories/<int:pk>/delete/",
        views.category_delete,
        name="category_delete"
    ),

    # ==========================================
    # COMPLAINTS
    # ==========================================

    path(
        "list/",
        views.complaint_list,
        name="complaint_list"
    ),

    path(
        "create/",
        views.complaint_create,
        name="complaint_create"
    ),

    path(
        "<int:pk>/",
        views.complaint_detail,
        name="complaint_detail"
    ),

    path(
        "<int:pk>/update/",
        views.complaint_update,
        name="complaint_update"
    ),

    # ==========================================
    # FEEDBACK
    # ==========================================

    path(
        "<int:pk>/feedback/",
        views.feedback_create,
        name="complaint_feedback"
    ),
]