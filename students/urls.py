from django.urls import path

from . import views


urlpatterns = [

    # ==========================================
    # STUDENTS
    # ==========================================

    path(
        "",
        views.student_list,
        name="student_list"
    ),

    path(
        "create/",
        views.student_create,
        name="student_create"
    ),

    path(
        "<int:pk>/",
        views.student_detail,
        name="student_detail"
    ),

    path(
        "<int:pk>/edit/",
        views.student_update,
        name="student_update"
    ),

    path(
        "<int:pk>/delete/",
        views.student_delete,
        name="student_delete"
    ),

    # ==========================================
    # ALLOCATIONS
    # ==========================================

    path(
        "allocations/",
        views.allocation_list,
        name="allocation_list"
    ),

    path(
        "allocations/create/",
        views.allocation_create,
        name="allocation_create"
    ),

    path(
        "allocations/<int:pk>/",
        views.allocation_detail,
        name="allocation_detail"
    ),

    path(
        "allocations/<int:pk>/vacate/",
        views.allocation_vacate,
        name="allocation_vacate"
    ),
]