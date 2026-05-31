from django.contrib import admin
from rooms.models import Room, Bed, RoomAllocation

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("room_number", "room_type", "capacity", "is_active",)
    list_filter = ("room_type", "is_active",)
    search_fields = ("room_number",)
    ordering = ("room_number",)

@admin.register(Bed)
class BedAdmin(admin.ModelAdmin):
    list_display = ("bed_number", "room", "is_occupied", "is_active",)
    list_filter = ("is_occupied", "is_active",)
    search_fields = ("bed_number",)

@admin.register(RoomAllocation)
class RoomAllocationAdmin(admin.ModelAdmin):
    list_display = ("student", "bed", "status", "allocated_at",)
    list_filter = ("status",)
    search_fields = ("student",)