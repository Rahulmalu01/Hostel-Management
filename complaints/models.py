from django.db import models

from accounts.models import User
from students.models import Student
from .managers import (
    ComplaintManager
)

class ComplaintCategory(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True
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
            "name"
        ]

        verbose_name = (
            "Complaint Category"
        )

        verbose_name_plural = (
            "Complaint Categories"
        )

    def __str__(self):

        return self.name


class Complaint(models.Model):

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    URGENT = "URGENT"

    PRIORITY_CHOICES = (

        (LOW, "Low"),

        (MEDIUM, "Medium"),

        (HIGH, "High"),

        (URGENT, "Urgent"),

    )

    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"
    REJECTED = "REJECTED"

    STATUS_CHOICES = (

        (OPEN, "Open"),

        (IN_PROGRESS, "In Progress"),

        (RESOLVED, "Resolved"),

        (CLOSED, "Closed"),

        (REJECTED, "Rejected"),

    )

    complaint_id = models.CharField(
        max_length=20,
        unique=True
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="complaints"
    )

    category = models.ForeignKey(
        ComplaintCategory,
        on_delete=models.PROTECT,
        related_name="complaints"
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to="complaints/",
        blank=True,
        null=True
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default=MEDIUM
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=OPEN
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_complaints"
    )

    resolution_notes = models.TextField(
        blank=True
    )

    resolved_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = [
            "-created_at"
        ]

    def __str__(self):

        return (
            f"{self.complaint_id}"
        )

    @property
    def is_open(self):

        return self.status in [

            self.OPEN,

            self.IN_PROGRESS,

        ]
    @property
    def days_open(self):

        from django.utils import timezone
        if self.resolved_at:

            return (
                self.resolved_at -
                self.created_at
            ).days
        return (
            timezone.now() -
            self.created_at
        ).days


    @property
    def can_receive_feedback(self):

        return self.status in [

            self.RESOLVED,

            self.CLOSED,

        ]
    @property
    def priority_badge(self):

        return {
            "LOW": "success",
            "MEDIUM": "primary",
            "HIGH": "warning",
            "URGENT": "danger",
        }.get(
            self.priority,
            "secondary"
        )
    objects = ComplaintManager()

class ComplaintFeedback(models.Model):

    complaint = models.OneToOneField(
        Complaint,
        on_delete=models.CASCADE,
        related_name="feedback"
    )

    rating = models.PositiveSmallIntegerField()

    feedback = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "-created_at"
        ]

    def __str__(self):

        return (
            f"{self.complaint.complaint_id}"
        )
    @property
    def is_positive(self):

        return self.rating >= 4