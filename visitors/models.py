from django.db import models

from accounts.models import User
from students.models import Student
from .managers import (
    VisitRequestManager
)

class Visitor(models.Model):

    PARENT = "PARENT"
    GUARDIAN = "GUARDIAN"
    SIBLING = "SIBLING"
    RELATIVE = "RELATIVE"
    FRIEND = "FRIEND"
    OTHER = "OTHER"

    RELATIONSHIP_CHOICES = (

        (PARENT, "Parent"),
        (GUARDIAN, "Guardian"),
        (SIBLING, "Sibling"),
        (RELATIVE, "Relative"),
        (FRIEND, "Friend"),
        (OTHER, "Other"),

    )

    full_name = models.CharField(
        max_length=255
    )

    phone_number = models.CharField(
        max_length=15
    )

    email = models.EmailField(
        blank=True
    )

    relationship = models.CharField(
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )

    address = models.TextField(
        blank=True
    )

    photo = models.ImageField(
        upload_to="visitors/photos/",
        blank=True,
        null=True
    )

    id_proof = models.FileField(
        upload_to="visitors/id_proofs/",
        blank=True,
        null=True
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
    @property
    def total_visits(self):

        return self.visit_requests.count()
    class Meta:

        ordering = ["full_name"]

    def __str__(self):

        return self.full_name


class VisitRequest(models.Model):

    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    COMPLETED = "COMPLETED"

    STATUS_CHOICES = (

        (PENDING, "Pending"),
        (APPROVED, "Approved"),
        (REJECTED, "Rejected"),
        (COMPLETED, "Completed"),

    )

    request_id = models.CharField(
        max_length=20,
        unique=True
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="visit_requests"
    )

    visitor = models.ForeignKey(
        Visitor,
        on_delete=models.CASCADE,
        related_name="visit_requests"
    )

    purpose = models.TextField()

    visit_date = models.DateField()

    expected_check_in = models.DateTimeField()

    expected_check_out = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=PENDING
    )

    approved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="approved_visits"
    )

    approval_remarks = models.TextField(
        blank=True
    )

    approved_at = models.DateTimeField(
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

        ordering = ["-created_at"]

    def __str__(self):

        return self.request_id

    @property
    def is_pending(self):

        return self.status == self.PENDING
    @property
    def can_be_approved(self):

        return self.status == self.PENDING
    objects = VisitRequestManager()


@property
def can_generate_gatepass(self):

    return self.status == self.APPROVED


class GatePass(models.Model):

    gatepass_number = models.CharField(
        max_length=20,
        unique=True
    )

    visit_request = models.OneToOneField(
        VisitRequest,
        on_delete=models.CASCADE,
        related_name="gatepass"
    )

    check_in_time = models.DateTimeField(
        null=True,
        blank=True
    )

    check_out_time = models.DateTimeField(
        null=True,
        blank=True
    )

    security_remarks = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["-created_at"]

    def __str__(self):

        return self.gatepass_number

    @property
    def is_active_visit(self):

        return (
            self.check_in_time and
            not self.check_out_time
        )
    @property
    def visitor_inside(self):

        return (
            self.check_in_time and
            not self.check_out_time
        )


    @property
    def visit_completed(self):

        return (
            self.check_in_time and
            self.check_out_time
        )
    @property
    def duration_inside(self):

        if self.check_in_time and self.check_out_time:

            return (
                self.check_out_time -
                self.check_in_time
            )

        return None