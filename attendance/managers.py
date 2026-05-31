from django.db import models


class AttendanceQuerySet(
    models.QuerySet
):

    def present(self):

        return self.filter(
            status="PRESENT"
        )

    def absent(self):

        return self.filter(
            status="ABSENT"
        )

    def late(self):

        return self.filter(
            status="LATE"
        )

    def on_leave(self):

        return self.filter(
            status="ON_LEAVE"
        )


class AttendanceManager(
    models.Manager
):

    def get_queryset(self):

        return AttendanceQuerySet(
            self.model,
            using=self._db
        )

    def present(self):

        return self.get_queryset().present()

    def absent(self):

        return self.get_queryset().absent()

    def late(self):

        return self.get_queryset().late()

    def on_leave(self):

        return self.get_queryset().on_leave()