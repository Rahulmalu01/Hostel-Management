from django.db.models.signals import post_save
from django.dispatch import receiver
from hostel.models import Hostel

@receiver(post_save,sender=Hostel)
def hostel_created(sender,instance,created,**kwargs):
    if created:
        # Future:
        # notifications
        # audit logs
        # analytics
        pass