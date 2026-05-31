from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def role_required(required_role):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request,"Please login first.")
                return redirect("login")
            if request.user.role != required_role:
                messages.error(request,"Access denied.")
                return redirect("home")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

student_required = role_required("STUDENT")
warden_required = role_required("WARDEN")
admin_required = role_required("ADMIN")