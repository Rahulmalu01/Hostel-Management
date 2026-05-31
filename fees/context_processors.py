from .models import (
    Invoice,
    Payment
)


def fee_statistics(
    request
):

    total_due = sum(

        invoice.balance

        for invoice in Invoice.objects.all()

    )

    total_collection = sum(

        payment.amount

        for payment in Payment.objects.all()

    )

    return {

        "fee_total_due":
        total_due,

        "fee_total_collection":
        total_collection,

    }