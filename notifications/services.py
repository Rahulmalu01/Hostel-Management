from .models import (
    Notification,
    NotificationLog
)


class NotificationService:

    @staticmethod
    def create_notification(
        recipient,
        title,
        message,
        notification_type="INFO",
        related_url=""
    ):

        return Notification.objects.create(

            recipient=recipient,

            title=title,

            message=message,

            notification_type=notification_type,

            related_url=related_url

        )

    @staticmethod
    def bulk_notification(
        users,
        title,
        message,
        audience,
        created_by=None
    ):

        count = 0

        for user in users:

            Notification.objects.create(

                recipient=user,

                title=title,

                message=message

            )

            count += 1

        NotificationLog.objects.create(

            title=title,

            audience=audience,

            total_sent=count,

            created_by=created_by

        )

        return count