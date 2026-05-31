from functools import wraps

from django.shortcuts import redirect

from django.contrib import messages


def visitor_management_required(
    view_func
):

    @wraps(view_func)

    def wrapper(
        request,
        *args,
        **kwargs
    ):

        if not request.user.is_authenticated:

            messages.error(
                request,
                "Please login first."
            )

            return redirect(
                "login"
            )

        allowed_roles = [

            "ADMIN",
            "WARDEN",
            "SECURITY",

        ]

        if request.user.role not in allowed_roles:

            messages.error(
                request,
                "Permission denied."
            )

            return redirect(
                "home"
            )

        return view_func(
            request,
            *args,
            **kwargs
        )

    return wrapper


def visit_request_required(
    view_func
):

    @wraps(view_func)

    def wrapper(
        request,
        *args,
        **kwargs
    ):

        if not request.user.is_authenticated:

            return redirect(
                "login"
            )

        allowed_roles = [

            "ADMIN",
            "WARDEN",
            "STUDENT",

        ]

        if request.user.role not in allowed_roles:

            messages.error(
                request,
                "Permission denied."
            )

            return redirect(
                "home"
            )

        return view_func(
            request,
            *args,
            **kwargs
        )

    return wrapper


def gatepass_management_required(
    view_func
):

    @wraps(view_func)

    def wrapper(
        request,
        *args,
        **kwargs
    ):

        if not request.user.is_authenticated:

            return redirect(
                "login"
            )

        allowed_roles = [

            "ADMIN",
            "SECURITY",

        ]

        if request.user.role not in allowed_roles:

            messages.error(
                request,
                "Permission denied."
            )

            return redirect(
                "home"
            )

        return view_func(
            request,
            *args,
            **kwargs
        )

    return wrapper