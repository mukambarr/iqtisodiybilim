from django import forms

from ..models.contact import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = [
            'full_name',
            'email',
            'telegram_username',
            'instagram_username',
            'phone_number',
            'subject',
            'message',
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ismingiz va familiyangiz'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@email.com'
            }),
            'telegram_username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Telegram Username...'
            }),
            'instagram_username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Instagram Username...'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+998...'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Mavzu...'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Fikringiz yoki savolingizni yozing...'
            }),
        }

    def clean_phone_number(self):
        phone = self.cleaned_data.get("phone_number")

        if phone and not phone.startswith("+998"):
            raise forms.ValidationError(
                "Telefon raqam +998 bilan boshlanishi kerak")

        return phone
