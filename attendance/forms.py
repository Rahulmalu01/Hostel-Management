from django import forms

from .models import (
    Attendance,
    LeaveRequest,
    CheckInOut
)


class AttendanceForm(forms.ModelForm):

    class Meta:

        model = Attendance

        fields = [

            "student",
            "date",
            "status",
            "remarks",

        ]

        widgets = {

            "student": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "remarks": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),

        }


class LeaveRequestForm(forms.ModelForm):

    class Meta:

        model = LeaveRequest

        fields = [

            "student",
            "start_date",
            "end_date",
            "reason",

        ]

        widgets = {

            "student": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "start_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "end_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "reason": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

        }

    def clean(self):

        cleaned_data = super().clean()

        start_date = cleaned_data.get(
            "start_date"
        )

        end_date = cleaned_data.get(
            "end_date"
        )

        if (
            start_date and
            end_date and
            end_date < start_date
        ):

            raise forms.ValidationError(
                "End date cannot be before start date."
            )

        return cleaned_data


class CheckInOutForm(forms.ModelForm):

    class Meta:

        model = CheckInOut

        fields = [

            "student",
            "check_in",
            "check_out",
            "purpose",
            "remarks",

        ]

        widgets = {

            "student": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "check_in": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "check_out": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "purpose": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "remarks": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),

        }