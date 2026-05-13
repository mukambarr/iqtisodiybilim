from django import forms

from django.contrib.auth import get_user_model


User = get_user_model()


class ChangeProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'bio', 'profile_image']
