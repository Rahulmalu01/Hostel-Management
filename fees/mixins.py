from django.contrib.auth.mixins import (
    LoginRequiredMixin
)

from django.core.exceptions import (
    PermissionDenied
)


class FeeManagementMixin(
    LoginRequiredMixin
):

    def dispatch(
        self,
        request,
        *args,
        **kwargs
    ):

        allowed_roles = [

            "ADMIN",

            "ACCOUNTANT",

            "WARDEN",

        ]

        if request.user.role not in allowed_roles:

            raise PermissionDenied

        return super().dispatch(
            request,
            *args,
            **kwargs
        )