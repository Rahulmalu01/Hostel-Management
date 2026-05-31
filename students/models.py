from django.db import models
from accounts.models import User
from rooms.models import Bed
from students.managers import StudentManager

class Student(models.Model):

    MALE = "MALE"
    FEMALE = "FEMALE"
    OTHER = "OTHER"

    GENDER_CHOICES = (
        (MALE, "Male"),
        (FEMALE, "Female"),
        (OTHER, "Other"),
    )

    FIRST_YEAR = "FIRST_YEAR"
    SECOND_YEAR = "SECOND_YEAR"
    THIRD_YEAR = "THIRD_YEAR"
    FOURTH_YEAR = "FOURTH_YEAR"

    YEAR_CHOICES = (
        (FIRST_YEAR, "First Year"),
        (SECOND_YEAR, "Second Year"),
        (THIRD_YEAR, "Third Year"),
        (FOURTH_YEAR, "Fourth Year"),
    )

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    GRADUATED = "GRADUATED"

    STATUS_CHOICES = (
        (ACTIVE, "Active"),
        (INACTIVE, "Inactive"),
        (GRADUATED, "Graduated"),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student_profile"
    )

    student_id = models.CharField(
        max_length=30,
        unique=True
    )

    roll_number = models.CharField(
        max_length=30,
        unique=True
    )

    course = models.CharField(
        max_length=100
    )

    department = models.CharField(
        max_length=100
    )

    year = models.CharField(
        max_length=20,
        choices=YEAR_CHOICES
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    blood_group = models.CharField(
        max_length=10,
        blank=True
    )

    phone_number = models.CharField(
        max_length=15
    )

    parent_name = models.CharField(
        max_length=150
    )

    parent_phone = models.CharField(
        max_length=15
    )

    emergency_contact = models.CharField(
        max_length=15
    )

    address = models.TextField()

    profile_picture = models.ImageField(
        upload_to="students/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=ACTIVE
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = [
            "student_id"
        ]

    def __str__(self):

        return (
            f"{self.student_id} - "
            f"{self.user.get_full_name()}"
        )

    @property
    def current_allocation(self):

        return self.allocations.filter(
            status=StudentAllocation.ACTIVE
        ).first()
    objects = StudentManager()
    @property
    def current_room(self):

        allocation = self.current_allocation

        if allocation:

            return (
                allocation.bed
                .room
                .room_number
            )

        return "-"
    @property
    def total_due(self):

        return sum(
            invoice.balance
            for invoice in self.invoices.all()
        )


class StudentAllocation(models.Model):

    ACTIVE = "ACTIVE"
    VACATED = "VACATED"
    TRANSFERRED = "TRANSFERRED"

    STATUS_CHOICES = (
        (ACTIVE, "Active"),
        (VACATED, "Vacated"),
        (TRANSFERRED, "Transferred"),
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="allocations"
    )

    bed = models.ForeignKey(
        Bed,
        on_delete=models.CASCADE,
        related_name="student_allocations"
    )

    allocated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="allocations_created"
    )

    allocated_at = models.DateTimeField(
        auto_now_add=True
    )

    vacated_at = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=ACTIVE
    )

    remarks = models.TextField(
        blank=True
    )

    class Meta:

        ordering = [
            "-allocated_at"
        ]

    def __str__(self):

        return (
            f"{self.student.student_id} -> "
            f"{self.bed}"
        )