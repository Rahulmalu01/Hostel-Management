from hostel.models import Hostel,Block,Floor

class HostelService:
    @staticmethod
    def total_hostels():
        return Hostel.objects.count()
    @staticmethod
    def active_hostels():
        return Hostel.objects.filter(is_active=True)
    @staticmethod
    def total_blocks():
        return Block.objects.count()
    @staticmethod
    def total_floors():
        return Floor.objects.count()
    @staticmethod
    def total_capacity():
        return sum(hostel.total_capacity for hostel in Hostel.objects.all())