from django import forms

from .models import Consultation


class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ["name", "email", "phone", "service", "preferred_date", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "+254 7XX XXX XXX"}),
            "service": forms.Select(
                choices=[
                    ("Accounting & Bookkeeping", "Accounting & Bookkeeping"),
                    ("Investment Advisory", "Investment Advisory"),
                    ("Corporate Secretarial", "Corporate Secretarial"),
                    ("Something else", "Something else"),
                ]
            ),
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "message": forms.Textarea(
                attrs={"rows": 4, "placeholder": "Tell us a little about what you need."}
            ),
        }
