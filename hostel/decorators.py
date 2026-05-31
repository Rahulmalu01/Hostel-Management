from django.shortcuts import redirect

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        user = request.user
        if not user.is_authenticated:
            return redirect("login")
        if user.role != "ADMIN":
            return redirect("home")
        if not user.is_email_verified:
            return redirect("verify_email")
        return view_func(request,*args,**kwargs)
    return wrapper