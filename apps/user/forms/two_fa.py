from django import forms


class TwoFAVerifyForm(forms.Form):
    code = forms.CharField(
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            'placeholder': '6 xonali kod',
            'autocomplete': 'off',
        })
    )
