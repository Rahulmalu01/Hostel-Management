from django.db import models

class HostelQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True)

class HostelManager(models.Manager):
    def get_queryset(self):
        return HostelQuerySet(self.model, using=self._db)
    def active(self):
        return self.get_queryset().active()