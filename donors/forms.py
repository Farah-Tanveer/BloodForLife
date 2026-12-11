from django import forms
from .models import Donor, BloodRequest


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ["name", "phone", "blood_group", "area", "last_donated"]
        widgets = {"last_donated": forms.DateInput(attrs={"type": "date"})}


class RequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ["patient_name", "blood_group", "hospital", "contact_phone"]
