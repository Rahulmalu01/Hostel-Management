from django import forms

from hostel.models import Hostel
from rooms.models import Room


class DateRangeForm(
    forms.Form
):

    start_date = forms.DateField(

        required=False,

        widget=forms.DateInput(
            attrs={
                "class": "form-control",
                "type": "date"
            }
        )
    )

    end_date = forms.DateField(

        required=False,

        widget=forms.DateInput(
            attrs={
                "class": "form-control",
                "type": "date"
            }
        )
    )


class OccupancyReportForm(
    forms.Form
):

    hostel = forms.ModelChoiceField(

        queryset=Hostel.objects.all(),

        required=False,

        empty_label="All Hostels",

        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )
    )


class StudentReportForm(
    DateRangeForm
):

    hostel = forms.ModelChoiceField(

        queryset=Hostel.objects.all(),

        required=False,

        empty_label="All Hostels",

        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )
    )

    status = forms.ChoiceField(

        required=False,

        choices=[

            ("", "All"),

            ("ACTIVE", "Active"),

            ("INACTIVE", "Inactive"),

        ],

        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )
    )


class AttendanceReportForm(
    DateRangeForm
):

    hostel = forms.ModelChoiceField(

        queryset=Hostel.objects.all(),

        required=False,

        empty_label="All Hostels",

        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )
    )


class ComplaintReportForm(
    DateRangeForm
):
    pass


class VisitorReportForm(
    DateRangeForm
):
    pass


class FeeReportForm(
    DateRangeForm
):
    pass