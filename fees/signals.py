from django.db.models.signals import (
    post_save
)

from django.dispatch import (
    receiver
)

from .models import Payment

from .services import (
    PaymentService
)


@receiver(
    post_save,
    sender=Payment
)
def generate_receipt(
    sender,
    instance,
    created,
    **kwargs
):

    if created:

        if not hasattr(
            instance,
            "receipt"
        ):

            PaymentService.process_payment(
                instance
            )