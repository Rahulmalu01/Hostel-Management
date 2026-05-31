from django import forms
from hostel.models import Hostel, Block, Floor

class HostelForm(forms.ModelForm):
    class Meta:
        model = Hostel
        fields = ["name", "code", "hostel_type", "description", "address", "image", "total_capacity", "is_active",]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "code": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "hostel_type": forms.Select(
                attrs={"class": "form-select"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),
            "address": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),
            "total_capacity": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
            "image": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            )
        }

class BlockForm(forms.ModelForm):
    class Meta:
        model = Block
        fields = "__all__"
        widgets = {
            "hostel": forms.Select(
                attrs={"class": "form-select"}
            ),
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter block name"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4, "placeholder": "Block description..."}
            ),
            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }

class FloorForm(forms.ModelForm):
    class Meta:
        model = Floor
        fields = "__all__"
        widgets = {
            "block": forms.Select(
                attrs={"class": "form-select"}
            ),
            "floor_number": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "Enter floor number"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4, "placeholder": "Floor description..."}
            ),
            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }