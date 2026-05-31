from functools import wraps

from django.shortcuts import (
    redirect
)

from django.contrib import messages


def fee_management_required(view_func):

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
            "ACCOUNTANT",

            "WARDEN",

        ]

        if request.user.role not in allowed_roles:

            messages.error(
                request,
                "Permission denied."
            )

            return redirect(
                "home"
            )

        if not request.user.is_email_verified:

            messages.warning(
                request,
                "Verify your email first."
            )

            return redirect(
                "verify_email"
            )

        return view_func(
            request,
            *args,
            **kwargs
        )

    return wrapper