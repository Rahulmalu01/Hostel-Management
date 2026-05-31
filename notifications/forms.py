from django import forms

from .models import (
    Notification,
    Announcement
)


class NotificationForm(
    forms.ModelForm
):

    class Meta:

        model = Notification

        fields = [

            "recipient",
            "title",
            "message",
            "notification_type",
            "related_url",

        ]

        widgets = {

            "recipient": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "title": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

            "notification_type": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "related_url": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }


class AnnouncementForm(
    forms.ModelForm
):

    class Meta:

        model = Announcement

        fields = [

            "title",
            "content",
            "audience",
            "publish_date",
            "expiry_date",
            "is_active",

        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 6
                }
            ),

            "audience": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "publish_date": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "expiry_date": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "is_active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),

        }

    def clean(self):

        cleaned_data = super().clean()

        publish_date = cleaned_data.get(
            "publish_date"
        )

        expiry_date = cleaned_data.get(
            "expiry_date"
        )

        if (

            publish_date and
            expiry_date and
            expiry_date <= publish_date

        ):

            raise forms.ValidationError(

                "Expiry date must be after publish date."

            )

        return cleaned_data