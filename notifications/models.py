from django.db import models

from accounts.models import User

from .managers import (
    NotificationManager
)

class Notification(models.Model):

    INFO = "INFO"
    SUCCESS = "SUCCESS"
    WARNING = "WARNING"
    ERROR = "ERROR"

    TYPE_CHOICES = (

        (INFO, "Info"),

        (SUCCESS, "Success"),

        (WARNING, "Warning"),

        (ERROR, "Error"),

    )

    recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    title = models.CharField(
        max_length=255
    )

    message = models.TextField()

    notification_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default=INFO
    )

    related_url = models.CharField(
        max_length=255,
        blank=True
    )

    is_read = models.BooleanField(
        default=False
    )

    read_at = models.DateTimeField(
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
            f"{self.recipient.email} - {self.title}"
        )

    @property
    def is_unread(self):

        return not self.is_read
    objects = NotificationManager()

    @property
    def badge_color(self):

        return {

            "INFO": "primary",

            "SUCCESS": "success",

            "WARNING": "warning",

            "ERROR": "danger",

        }.get(
            self.notification_type,
            "secondary"
        )


class Announcement(models.Model):

    ALL = "ALL"
    STUDENTS = "STUDENTS"
    WARDENS = "WARDENS"
    SECURITY = "SECURITY"

    AUDIENCE_CHOICES = (

        (ALL, "All Users"),

        (STUDENTS, "Students"),

        (WARDENS, "Wardens"),

        (SECURITY, "Security"),

    )

    title = models.CharField(
        max_length=255
    )

    content = models.TextField()

    audience = models.CharField(
        max_length=20,
        choices=AUDIENCE_CHOICES,
        default=ALL
    )

    publish_date = models.DateTimeField()

    expiry_date = models.DateTimeField(
        null=True,
        blank=True
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="announcements"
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
            "-publish_date"
        ]

    def __str__(self):

        return self.title

    @property
    def is_published(self):

        from django.utils import timezone

        return (
            self.publish_date <=
            timezone.now()
        )
    @property
    def is_expired(self):

        from django.utils import timezone

        if self.expiry_date:

            return (
                timezone.now() >
                self.expiry_date
            )

        return False
    
class NotificationLog(models.Model):

    title = models.CharField(
        max_length=255
    )

    audience = models.CharField(
        max_length=50
    )

    total_sent = models.PositiveIntegerField(
        default=0
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.title