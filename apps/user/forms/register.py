from django import forms

from django.contrib.auth import get_user_model


User = get_user_model()


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control border-end-0',
            'placeholder': 'kamida 6 belgi',
            'style': 'border-radius:8px 0 0 8px; padding:10px 14px; font-size:14px',
            'required': True,
        })
    )

    class Meta:
        model = User
        fields = ['email']

        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'sizningemail@email.com',
                'style': 'border-radius:8px; padding:10px 14px; font-size:14px',
                'required': True,
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("bu email band")

        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        email = cleaned_data.get('email')

        if password:
            if len(password) < 6:
                self.add_error('password', "parol kamida 6 belgidan iborat bo'lishi kerak")
            elif password == email:
                self.add_error('password', "parol email bilan bir xil bo'lishi mumkin emas")

        return cleaned_data