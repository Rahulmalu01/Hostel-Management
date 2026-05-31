from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


class EmailVerifiedMixin(LoginRequiredMixin):
    # Allow access only to users with verified email.
    def dispatch(self, request, *args, **kwargs):
        if not request.user.email_verified:
            raise PermissionDenied("Email verification required.")
        return super().dispatch(request, *args, **kwargs)

class RoleRequiredMixin(LoginRequiredMixin):
    # Base role mixin.
    allowed_roles = []
    def dispatch(self, request, *args, **kwargs):
        if request.user.role not in self.allowed_roles:
            raise PermissionDenied("You do not have permission to access this page.")
        return super().dispatch(request, *args, **kwargs)

class StudentRequiredMixin(RoleRequiredMixin):
    # Student only access.
    allowed_roles = ["STUDENT"]

class WardenRequiredMixin(RoleRequiredMixin):
    # Warden only access.
    allowed_roles = ["WARDEN"]

class AdminRequiredMixin(RoleRequiredMixin):
    # Admin only access.
    allowed_roles = ["ADMIN"]

class StudentEmailVerifiedMixin(EmailVerifiedMixin,StudentRequiredMixin):
    # Verified Student only.
    pass

class WardenEmailVerifiedMixin(EmailVerifiedMixin,WardenRequiredMixin):
    # Verified Warden only.
    pass

class AdminEmailVerifiedMixin(EmailVerifiedMixin,AdminRequiredMixin):
    # Verified Admin only.
    pass