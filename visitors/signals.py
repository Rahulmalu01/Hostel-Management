from django.db.models.signals import (
    post_save
)

from django.dispatch import (
    receiver
)

from .models import VisitRequest


@receiver(
    post_save,
    sender=VisitRequest
)
def visit_request_created(
    sender,
    instance,
    created,
    **kwargs
):

    if created:

        print(
            f"Visit Request Created: "
            f"{instance.request_id}"
        )