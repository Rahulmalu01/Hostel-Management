from django.db.models.signals import (
    post_save
)

from django.dispatch import (
    receiver
)

from .models import Complaint


@receiver(
    post_save,
    sender=Complaint
)
def complaint_created(
    sender,
    instance,
    created,
    **kwargs
):

    if created:

        print(
            f"Complaint Created: "
            f"{instance.complaint_id}"
        )