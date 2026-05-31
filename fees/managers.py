from django.db import models


class InvoiceQuerySet(
    models.QuerySet
):

    def paid(self):

        return self.filter(
            status="PAID"
        )

    def pending(self):

        return self.filter(
            status="PENDING"
        )

    def overdue(self):

        return self.filter(
            status="OVERDUE"
        )


class InvoiceManager(
    models.Manager
):

    def get_queryset(self):

        return InvoiceQuerySet(
            self.model,
            using=self._db
        )

    def paid(self):

        return self.get_queryset().paid()

    def pending(self):

        return self.get_queryset().pending()

    def overdue(self):

        return self.get_queryset().overdue()