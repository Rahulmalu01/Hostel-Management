from django.db import models
from hostel.models import Floor
from rooms.managers import RoomManager

class Room(models.Model):
    SINGLE = "SINGLE"
    DOUBLE = "DOUBLE"
    TRIPLE = "TRIPLE"
    QUAD = "QUAD"
    DORMITORY = "DORMITORY"
    ROOM_TYPES = (
        (SINGLE, "Single"),
        (DOUBLE, "Double"),
        (TRIPLE, "Triple"),
        (QUAD, "Quad"),
        (DORMITORY, "Dormitory"),
    )
    floor = models.ForeignKey(Floor,on_delete=models.CASCADE,related_name="rooms")
    room_number = models.CharField(max_length=20)
    room_type = models.CharField(max_length=20,choices=ROOM_TYPES)
    capacity = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["floor", "room_number"],name="unique_room_per_floor")]
        ordering = ["room_number"]
    @property
    def occupied_beds(self):
        return self.beds.filter(is_occupied=True).count()
    @property
    def available_beds(self):
        return self.capacity - self.occupied_beds
    @property
    def occupancy_percentage(self):
        if self.capacity == 0:
            return 0
        return round((self.occupied_beds / self.capacity) * 100)
    objects = RoomManager()
    def __str__(self):
        return self.room_number

class Bed(models.Model):
    room = models.ForeignKey(Room,on_delete=models.CASCADE,related_name="beds")
    bed_number = models.CharField(max_length=10)
    is_occupied = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["room", "bed_number"],name="unique_bed_per_room")]
        ordering = ["bed_number"]
    def __str__(self):
        return (f"{self.room.room_number}" f" - {self.bed_number}")

class RoomAllocation(models.Model):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    STATUS_CHOICES = ((ACTIVE, "Active"),(COMPLETED, "Completed"),(CANCELLED, "Cancelled"),)
    bed = models.ForeignKey(Bed,on_delete=models.CASCADE,related_name="allocations")
    student = models.CharField(max_length=255)
    allocated_at = models.DateTimeField(auto_now_add=True)
    vacated_at = models.DateTimeField(null=True,blank=True)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default=ACTIVE)
    remarks = models.TextField(blank=True)
    class Meta:
        ordering = ["-allocated_at"]
    def __str__(self):
        return (f"{self.student}" f" -> {self.bed}")