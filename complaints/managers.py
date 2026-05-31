from django.db import models


class ComplaintQuerySet(
    models.QuerySet
):

    def open(self):

        return self.filter(
            status="OPEN"
        )

    def in_progress(self):

        return self.filter(
            status="IN_PROGRESS"
        )

    def resolved(self):

        return self.filter(
            status="RESOLVED"
        )

    def urgent(self):

        return self.filter(
            priority="URGENT"
        )


class ComplaintManager(
    models.Manager
):

    def get_queryset(self):

        return ComplaintQuerySet(
            self.model,
            using=self._db
        )

    def open(self):

        return self.get_queryset().open()

    def resolved(self):

        return self.get_queryset().resolved()

    def urgent(self):

        return self.get_queryset().urgent()