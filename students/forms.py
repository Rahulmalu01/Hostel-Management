from django import forms

from .models import (
    Student,
    StudentAllocation
)

from rooms.models import Bed


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        exclude = (
            "created_at",
            "updated_at",
        )

        widgets = {

            "user": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "student_id": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "roll_number": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "course": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "department": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "year": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "gender": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "date_of_birth": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "blood_group": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "phone_number": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "parent_name": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "parent_phone": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "emergency_contact": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

            "profile_picture": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "is_active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }

    def clean_phone_number(self):

        phone = self.cleaned_data.get(
            "phone_number"
        )

        if len(phone) < 10:

            raise forms.ValidationError(
                "Invalid phone number."
            )

        return phone


class StudentAllocationForm(forms.ModelForm):

    class Meta:

        model = StudentAllocation

        fields = [
            "student",
            "bed",
            "remarks"
        ]

        widgets = {

            "student": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "bed": forms.Select(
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

    def __init__(
        self,
        *args,
        **kwargs
    ):

        super().__init__(
            *args,
            **kwargs
        )

        self.fields[
            "bed"
        ].queryset = Bed.objects.filter(
            is_occupied=False,
            is_active=True
        )

    def clean_bed(self):

        bed = self.cleaned_data.get(
            "bed"
        )

        if bed.is_occupied:

            raise forms.ValidationError(
                "This bed is already occupied."
            )

        return bed