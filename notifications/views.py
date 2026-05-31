from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib import messages

from django.utils import timezone

from .models import (
    Notification,
    Announcement
)

from .forms import (
    AnnouncementForm
)

from .decorators import (
    notification_access_required,
    announcement_management_required
)


# =====================================================
# DASHBOARD
# =====================================================

@notification_access_required
def dashboard(request):

    total_notifications = (
        Notification.objects.filter(
            recipient=request.user
        ).count()
    )

    unread_notifications = (
        Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).count()
    )

    total_announcements = (
        Announcement.objects.filter(
            is_active=True
        ).count()
    )

    recent_notifications = (
        Notification.objects.filter(
            recipient=request.user
        )[:10]
    )

    context = {

        "total_notifications":
        total_notifications,

        "unread_notifications":
        unread_notifications,

        "total_announcements":
        total_announcements,

        "recent_notifications":
        recent_notifications,

    }

    return render(
        request,
        "notifications/dashboard.html",
        context
    )


# =====================================================
# NOTIFICATIONS
# =====================================================

@notification_access_required
def notification_list(request):

    notifications = (
        Notification.objects.filter(
            recipient=request.user
        )
    )

    notification_type = request.GET.get(
        "type"
    )

    if notification_type:

        notifications = notifications.filter(
            notification_type=notification_type
        )

    context = {

        "notifications":
        notifications

    }

    return render(
        request,
        "notifications/notification_list.html",
        context
    )


@notification_access_required
def notification_detail(
    request,
    pk
):

    notification = get_object_or_404(

        Notification,

        pk=pk,

        recipient=request.user

    )

    context = {

        "notification":
        notification

    }

    return render(
        request,
        "notifications/notification_detail.html",
        context
    )


@notification_access_required
def mark_as_read(
    request,
    pk
):

    notification = get_object_or_404(

        Notification,

        pk=pk,

        recipient=request.user

    )

    notification.is_read = True

    notification.read_at = (
        timezone.now()
    )

    notification.save()

    if notification.related_url:

        return redirect(
            notification.related_url
        )

    return redirect(
        "notification_detail",
        notification.pk
    )


@notification_access_required
def mark_all_read(request):

    notifications = Notification.objects.filter(

        recipient=request.user,

        is_read=False

    )

    notifications.update(

        is_read=True,

        read_at=timezone.now()

    )

    messages.success(

        request,

        "All notifications marked as read."

    )

    return redirect(
        "notification_list"
    )


# =====================================================
# ANNOUNCEMENTS
# =====================================================

@notification_access_required
def announcement_list(request):

    announcements = Announcement.objects.filter(
        is_active=True
    )

    user_role = request.user.role

    if user_role == "STUDENT":

        announcements = announcements.filter(
            audience__in=[
                "ALL",
                "STUDENTS"
            ]
        )

    elif user_role == "WARDEN":

        announcements = announcements.filter(
            audience__in=[
                "ALL",
                "WARDENS"
            ]
        )

    elif user_role == "SECURITY":

        announcements = announcements.filter(
            audience__in=[
                "ALL",
                "SECURITY"
            ]
        )

    context = {

        "announcements":
        announcements

    }

    return render(
        request,
        "notifications/announcement_list.html",
        context
    )


@announcement_management_required
def announcement_create(request):

    if request.method == "POST":

        form = AnnouncementForm(
            request.POST
        )

        if form.is_valid():

            announcement = form.save(
                commit=False
            )

            announcement.created_by = (
                request.user
            )

            announcement.save()

            messages.success(

                request,

                "Announcement created successfully."

            )

            return redirect(
                "announcement_list"
            )

    else:

        form = AnnouncementForm()

    context = {

        "form":
        form

    }

    return render(
        request,
        "notifications/announcement_form.html",
        context
    )


@notification_access_required
def announcement_detail(
    request,
    pk
):

    announcement = get_object_or_404(
        Announcement,
        pk=pk
    )

    context = {

        "announcement":
        announcement

    }

    return render(
        request,
        "notifications/announcement_detail.html",
        context
    )


@announcement_management_required
def announcement_update(
    request,
    pk
):

    announcement = get_object_or_404(
        Announcement,
        pk=pk
    )

    if request.method == "POST":

        form = AnnouncementForm(

            request.POST,

            instance=announcement

        )

        if form.is_valid():

            form.save()

            messages.success(

                request,

                "Announcement updated successfully."

            )

            return redirect(
                "announcement_detail",
                announcement.pk
            )

    else:

        form = AnnouncementForm(
            instance=announcement
        )

    context = {

        "form":
        form,

        "object":
        announcement

    }

    return render(
        request,
        "notifications/announcement_form.html",
        context
    )


@announcement_management_required
def announcement_delete(
    request,
    pk
):

    announcement = get_object_or_404(
        Announcement,
        pk=pk
    )

    if request.method == "POST":

        announcement.is_active = False

        announcement.save()

        messages.success(

            request,

            "Announcement archived."

        )

        return redirect(
            "announcement_list"
        )

    context = {

        "object":
        announcement

    }

    return render(
        request,
        "notifications/announcement_delete.html",
        context
    )