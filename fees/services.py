from .models import (
    Invoice,
    Payment,
    Receipt
)


class PaymentService:

    @staticmethod
    def process_payment(
        payment
    ):

        invoice = payment.invoice

        invoice.amount_paid += (
            payment.amount
        )

        if invoice.amount_paid >= invoice.amount:

            invoice.status = Invoice.PAID

        elif invoice.amount_paid > 0:

            invoice.status = (
                Invoice.PARTIAL
            )

        invoice.save()

        receipt = Receipt.objects.create(

            receipt_number=
            f"REC-{Receipt.objects.count()+1:05d}",

            payment=payment

        )

        return receipt