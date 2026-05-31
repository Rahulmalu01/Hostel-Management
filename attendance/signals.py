from django.db.models.signals import (
    post_save
)

from django.dispatch import (
    receiver
)

from .models import (
    LeaveRequest
)


@receiver(
    post_save,
    sender=LeaveRequest
)
def leave_request_created(
    sender,
    instance,
    created,
    **kwargs
):

    if created:

        print(
            f"Leave Request Created: "
            f"{instance.student.student_id}"
        )