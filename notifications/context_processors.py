from .models import Notification


def notification_counter(
    request
):

    if request.user.is_authenticated:

        unread = Notification.objects.filter(

            recipient=request.user,

            is_read=False

        ).count()

        return {

            "unread_notifications":
            unread

        }

    return {

        "unread_notifications":
        0

    }