from rooms.models import Room, Bed

def room_statistics(request):
    return {
        "total_rooms": Room.objects.count(),
        "active_rooms": Room.objects.filter(is_active=True).count(),
        "total_beds": Bed.objects.count(),
    }