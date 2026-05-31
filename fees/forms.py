from django import forms

from .models import (
    FeeStructure,
    Invoice,
    Payment
)


class FeeStructureForm(forms.ModelForm):

    class Meta:

        model = FeeStructure

        fields = "__all__"

        widgets = {

            "name": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "fee_type": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "amount": forms.NumberInput(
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


class InvoiceForm(forms.ModelForm):

    class Meta:

        model = Invoice

        fields = [

            "student",
            "fee_structure",
            "amount",
            "due_date",
            "remarks",

        ]

        widgets = {

            "student": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "fee_structure": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "due_date": forms.DateInput(
                attrs={
                    "type": "date",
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


class PaymentForm(forms.ModelForm):

    class Meta:

        model = Payment

        fields = [

            "invoice",
            "amount",
            "payment_method",
            "transaction_id",
            "remarks",

        ]

        widgets = {

            "invoice": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "payment_method": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "transaction_id": forms.TextInput(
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

    def clean(self):

        cleaned_data = super().clean()

        invoice = cleaned_data.get(
            "invoice"
        )

        amount = cleaned_data.get(
            "amount"
        )

        if invoice and amount:

            if amount > invoice.balance:

                raise forms.ValidationError(
                    "Amount exceeds invoice balance."
                )

        return cleaned_data