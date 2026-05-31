from django.urls import path

from . import views

urlpatterns = [

    # =====================================
    # DASHBOARD
    # =====================================

    path(
        "",
        views.dashboard,
        name="visitor_dashboard"
    ),

    # =====================================
    # VISITORS
    # =====================================

    path(
        "list/",
        views.visitor_list,
        name="visitor_list"
    ),

    path(
        "create/",
        views.visitor_create,
        name="visitor_create"
    ),

    path(
        "<int:pk>/",
        views.visitor_detail,
        name="visitor_detail"
    ),

    path(
        "<int:pk>/update/",
        views.visitor_update,
        name="visitor_update"
    ),

    path(
        "<int:pk>/delete/",
        views.visitor_delete,
        name="visitor_delete"
    ),

    # =====================================
    # VISIT REQUESTS
    # =====================================

    path(
        "requests/",
        views.visit_request_list,
        name="visit_request_list"
    ),

    path(
        "requests/create/",
        views.visit_request_create,
        name="visit_request_create"
    ),

    path(
        "requests/<int:pk>/",
        views.visit_request_detail,
        name="visit_request_detail"
    ),

    path(
        "requests/<int:pk>/approve/",
        views.visit_request_approve,
        name="visit_request_approve"
    ),

    path(
        "requests/<int:pk>/reject/",
        views.visit_request_reject,
        name="visit_request_reject"
    ),

    # =====================================
    # GATE PASSES
    # =====================================

    path(
        "gatepasses/",
        views.gatepass_list,
        name="gatepass_list"
    ),

    path(
        "gatepasses/<int:pk>/",
        views.gatepass_detail,
        name="gatepass_detail"
    ),

    path(
        "gatepasses/<int:pk>/checkin/",
        views.gatepass_checkin,
        name="gatepass_checkin"
    ),

    path(
        "gatepasses/<int:pk>/checkout/",
        views.gatepass_checkout,
        name="gatepass_checkout"
    ),

]