from django import forms

from .models import (
    ComplaintCategory,
    Complaint,
    ComplaintFeedback
)


class ComplaintCategoryForm(
    forms.ModelForm
):

    class Meta:

        model = ComplaintCategory

        fields = "__all__"

        widgets = {

            "name": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

            "is_active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),

        }


class ComplaintForm(
    forms.ModelForm
):

    class Meta:

        model = Complaint

        fields = [

            "category",
            "title",
            "description",
            "image",
            "priority",

        ]

        widgets = {

            "category": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "title": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5
                }
            ),

            "priority": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

        }


class ComplaintUpdateForm(
    forms.ModelForm
):

    class Meta:

        model = Complaint

        fields = [

            "assigned_to",
            "status",
            "resolution_notes",

        ]

        widgets = {

            "assigned_to": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "resolution_notes": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

        }


class ComplaintFeedbackForm(
    forms.ModelForm
):

    class Meta:

        model = ComplaintFeedback

        fields = [

            "rating",
            "feedback",

        ]

        widgets = {

            "rating": forms.Select(
                choices=[

                    (1, "⭐"),

                    (2, "⭐⭐"),

                    (3, "⭐⭐⭐"),

                    (4, "⭐⭐⭐⭐"),

                    (5, "⭐⭐⭐⭐⭐"),

                ],
                attrs={
                    "class": "form-select"
                }
            ),

            "feedback": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),

        }

    def clean_rating(self):

        rating = self.cleaned_data.get(
            "rating"
        )

        if rating < 1 or rating > 5:

            raise forms.ValidationError(
                "Rating must be between 1 and 5."
            )

        return rating