from django.shortcuts import redirect
from django.urls import reverse


class EmailVerificationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    def __call__(self, request):
        if request.user.is_authenticated:
            allowed_urls = [
                reverse("verify_email"),
                reverse("resend_otp"),
                reverse("logout"),
            ]
            current_path = request.path
            if (not request.user.email_verified and current_path not in allowed_urls and not current_path.startswith("/admin/") and not current_path.startswith("/accounts/password-reset/") and not current_path.startswith("/accounts/reset/")):
                return redirect("verify_email")
        response = self.get_response(request)
        return response