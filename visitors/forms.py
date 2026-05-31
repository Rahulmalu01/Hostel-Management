from django import forms

from .models import (
    Visitor,
    VisitRequest,
    GatePass
)


class VisitorForm(forms.ModelForm):

    class Meta:

        model = Visitor

        fields = [

            "full_name",
            "phone_number",
            "email",
            "relationship",
            "address",
            "photo",
            "id_proof",

        ]

        widgets = {

            "full_name": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "phone_number": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "relationship": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),

        }

    def clean_phone_number(self):

        phone = self.cleaned_data.get(
            "phone_number"
        )

        if len(phone) < 10:

            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        return phone


class VisitRequestForm(forms.ModelForm):

    class Meta:

        model = VisitRequest

        fields = [

            "visitor",
            "purpose",
            "visit_date",
            "expected_check_in",
            "expected_check_out",

        ]

        widgets = {

            "visitor": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "purpose": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

            "visit_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "expected_check_in": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "expected_check_out": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

        }

    def clean(self):

        cleaned_data = super().clean()

        check_in = cleaned_data.get(
            "expected_check_in"
        )

        check_out = cleaned_data.get(
            "expected_check_out"
        )

        if (
            check_in and
            check_out and
            check_out <= check_in
        ):

            raise forms.ValidationError(
                "Check-out time must be after check-in time."
            )

        return cleaned_data


class GatePassForm(forms.ModelForm):

    class Meta:

        model = GatePass

        fields = [

            "check_in_time",
            "check_out_time",
            "security_remarks",

        ]

        widgets = {

            "check_in_time": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "check_out_time": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "security_remarks": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),

        }