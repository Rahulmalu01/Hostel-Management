from django.db.models.signals import post_save
from django.dispatch import receiver
from rooms.models import Room
from rooms.services import RoomService

@receiver(post_save,sender=Room)
def create_room_beds(sender,instance,created,**kwargs):
    if created:
        RoomService.create_beds(instance)