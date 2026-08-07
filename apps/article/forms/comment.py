from django import forms
from ..models.comment import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["rate", "comment"]

        labels = {
            "rate": "Baholash",
            "comment": "Izoh",
        }

        error_messages = {
            "rate": {
                "required": "Baholashni tanlang",
            },
            "comment": {
                "required": "Izoh qoldiring",
            },
        }

        widgets = {
            "rate": forms.Select(attrs={
                "class": "cf-select"
            }),
            "comment": forms.Textarea(attrs={
                "class": "cf-textarea",
                "placeholder": "Izoh qoldiring..."
            }),
        }
