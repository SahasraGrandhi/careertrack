from django import forms
from .models import Certification


class CertificationForm(forms.ModelForm):

    class Meta:
        model = Certification

        fields = [
            "name",
            "provider",
            "date",
            "credential_link",
        ]

        widgets = {
            "date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            ),
        }