from django.db import models

class Hostel(models.Model):
    MALE = "MALE"
    FEMALE = "FEMALE"
    MIXED = "MIXED"
    HOSTEL_TYPES = (
        (MALE, "Male"),
        (FEMALE, "Female"),
        (MIXED, "Mixed"),
    )
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    hostel_type = models.CharField(max_length=10, choices=HOSTEL_TYPES)
    description = models.TextField(blank=True)
    address = models.TextField()
    image = models.ImageField(upload_to="hostels/",blank=True,null=True)
    total_capacity = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["name"]
    @property
    def total_blocks(self):
        return self.blocks.count()
    @property
    def total_floors(self):
        return Floor.objects.filter(block__hostel=self).count()
    def __str__(self):
        return f"{self.name} ({self.code})"

class Block(models.Model):
    hostel = models.ForeignKey(Hostel,on_delete=models.CASCADE,related_name="blocks")
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["hostel", "name"],name="unique_block_per_hostel")]
        ordering = ["name"]
    def __str__(self):
        return f"{self.hostel.name} - {self.name}"

class Floor(models.Model):
    block = models.ForeignKey(Block,on_delete=models.CASCADE,related_name="floors")
    floor_number = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["block", "floor_number"],name="unique_floor_per_block")]
        ordering = ["floor_number"]
    def __str__(self):
        return (f"{self.block.name} " f"- Floor {self.floor_number}")