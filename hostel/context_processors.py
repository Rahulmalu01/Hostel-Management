from hostel.models import Hostel, Block, Floor

def hostel_stats(request):
    return {
        "hostel_count":Hostel.objects.count(),
        "block_count":Block.objects.count(),
        "floor_count":Floor.objects.count(),
    }