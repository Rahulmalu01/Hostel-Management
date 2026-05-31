from django import forms
from rooms.models import Room, Bed

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ["floor", "room_number", "room_type", "capacity", "description", "is_active",]
        widgets = {
            "floor": forms.Select(
                attrs={"class": "form-select"}
            ),
            "room_number": forms.TextInput(
                attrs={"class": "form-control","placeholder": "Enter room number"}
            ),
            "room_type": forms.Select(
                attrs={"class": "form-select"}
            ),
            "capacity": forms.NumberInput(
                attrs={"class": "form-control","min": 1}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control","rows": 4,"placeholder": "Room description"}
            ),
            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }

    def clean_capacity(self):
        capacity = self.cleaned_data.get("capacity")
        if capacity <= 0:
            raise forms.ValidationError("Capacity must be greater than 0.")
        return capacity

class BedForm(forms.ModelForm):
    class Meta:
        model = Bed
        fields = ["room", "bed_number", "is_occupied", "is_active",]
        widgets = {
            "room": forms.Select(
                attrs={"class": "form-select"}
            ),
            "bed_number": forms.TextInput(
                attrs={"class": "form-control","placeholder": "Bed Number"}
            ),
            "is_occupied": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }