from django.contrib import admin

from .models import (
    Notification,
    Announcement,
    NotificationLog
)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = (
        "recipient",
        "title",
        "notification_type",
        "is_read",
        "created_at",
    )

    list_filter = (
        "notification_type",
        "is_read",
    )

    search_fields = (
        "title",
        "recipient__email",
    )


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "audience",
        "publish_date",
        "is_active",
    )

    list_filter = (
        "audience",
        "is_active",
    )

    search_fields = (
        "title",
    )


@admin.register(NotificationLog)
class NotificationLogAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "audience",
        "total_sent",
        "created_at",
    )