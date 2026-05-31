from django.contrib import admin
from hostel.models import Hostel, Block, Floor


class BlockInline(admin.TabularInline):
    model = Block
    extra = 0

@admin.register(Hostel)
class HostelAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "hostel_type", "total_capacity", "is_active",)
    search_fields = ("name","code",)
    list_filter = ("hostel_type", "is_active",)
    inlines = [BlockInline]

@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ("name", "hostel", "is_active",)
    search_fields = ("name",)
    list_filter = ("hostel", "is_active",)

@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ("floor_number", "block", "is_active",)
    list_filter = ("block", "is_active",)