from rooms.models import Room, Bed

class RoomService:
    @staticmethod
    def create_beds(room):
        existing = room.beds.count()
        if existing >= room.capacity:
            return
        for i in range(existing + 1, room.capacity + 1):
            Bed.objects.create(room=room, bed_number=f"B{i}")
    @staticmethod
    def deactivate_room(room):
        room.is_active = False
        room.save()