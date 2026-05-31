from django.db import models

class RoomQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True)
    def inactive(self):
        return self.filter(is_active=False)
    def available(self):
        return self.filter(is_active=True)

class RoomManager(models.Manager):
    def get_queryset(self):
        return RoomQuerySet(self.model,using=self._db)
    def active(self):
        return self.get_queryset().active()
    def inactive(self):
        return self.get_queryset().inactive()
    def available(self):
        return self.get_queryset().available()