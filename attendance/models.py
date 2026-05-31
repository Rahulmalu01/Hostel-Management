from django.db import models

from accounts.models import User
from students.models import Student

from .managers import (
    AttendanceManager
)

class Attendance(models.Model):

    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    LATE = "LATE"
    ON_LEAVE = "ON_LEAVE"

    STATUS_CHOICES = (

        (PRESENT, "Present"),
        (ABSENT, "Absent"),
        (LATE, "Late"),
        (ON_LEAVE, "On Leave"),

    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )

    date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=PRESENT
    )

    remarks = models.TextField(
        blank=True
    )

    marked_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="attendance_marked"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        unique_together = (
            "student",
            "date"
        )

        ordering = [
            "-date"
        ]

    objects = AttendanceManager()

    @property
    def is_present(self):

        return self.status == self.PRESENT

    def __str__(self):

        return (
            f"{self.student.student_id} - "
            f"{self.date}"
        )


class LeaveRequest(models.Model):

    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

    STATUS_CHOICES = (

        (PENDING, "Pending"),
        (APPROVED, "Approved"),
        (REJECTED, "Rejected"),

    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="leave_requests"
    )

    start_date = models.DateField()

    end_date = models.DateField()

    reason = models.TextField()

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
        related_name="approved_leaves"
    )

    approved_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    @property
    def total_days(self):
        return (
            self.end_date -
            self.start_date
        ).days + 1

    class Meta:

        ordering = [
            "-created_at"
        ]

    def __str__(self):

        return (
            f"{self.student.student_id}"
        )


class CheckInOut(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="checkin_logs"
    )

    check_in = models.DateTimeField(
        null=True,
        blank=True
    )

    check_out = models.DateTimeField(
        null=True,
        blank=True
    )

    purpose = models.CharField(
        max_length=255
    )

    remarks = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "-created_at"
        ]

    def __str__(self):

        return (
            f"{self.student.student_id}"
        )

    @property
    def is_inside_hostel(self):

        return (
            self.check_in and
            not self.check_out
        )
    @property
    def duration_outside(self):

        if self.check_out and self.check_in:

            return (
                self.check_in -
                self.check_out
            )

        return None