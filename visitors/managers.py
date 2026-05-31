from django.db import models


class VisitRequestQuerySet(
    models.QuerySet
):

    def pending(self):

        return self.filter(
            status="PENDING"
        )

    def approved(self):

        return self.filter(
            status="APPROVED"
        )

    def completed(self):

        return self.filter(
            status="COMPLETED"
        )


class VisitRequestManager(
    models.Manager
):

    def get_queryset(self):

        return VisitRequestQuerySet(
            self.model,
            using=self._db
        )

    def pending(self):

        return self.get_queryset().pending()

    def approved(self):

        return self.get_queryset().approved()