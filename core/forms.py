from django import forms


class FAQMessageForm(forms.Form):
    name = forms.CharField(
        max_length=120,
        label="Your name",
        widget=forms.TextInput(attrs={"placeholder": "Your full name"}),
    )
    email = forms.EmailField(
        label="Your email",
        widget=forms.EmailInput(attrs={"placeholder": "you@example.com"}),
    )
    message = forms.CharField(
        label="Your message",
        max_length=2000,
        widget=forms.Textarea(
            attrs={"rows": 4, "placeholder": "How can we help?"}
        ),
    )
