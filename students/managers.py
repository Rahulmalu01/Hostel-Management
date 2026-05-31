from django.db import models


class StudentQuerySet(models.QuerySet):

    def active(self):

        return self.filter(
            is_active=True
        )

    def inactive(self):

        return self.filter(
            is_active=False
        )

    def allocated(self):

        return self.filter(
            allocations__status="ACTIVE"
        ).distinct()


class StudentManager(models.Manager):

    def get_queryset(self):

        return StudentQuerySet(
            self.model,
            using=self._db
        )

    def active(self):

        return self.get_queryset().active()

    def allocated(self):

        return self.get_queryset().allocated()