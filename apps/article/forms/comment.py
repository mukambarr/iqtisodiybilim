from django import forms
from ..models.comment import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["rate", "comment"]

        labels = {
            "rate": "Baholash",
            "comment": "Sharh",
        }

        error_messages = {
            "rate": {
                "required": "Baholashni tanlang",
            },
            "comment": {
                "required": "Sharhni kiriting",
            },
        }

        widgets = {
            "rate": forms.Select(attrs={
                "class": "cf-select"
            }),
            "comment": forms.Textarea(attrs={
                "class": "cf-textarea",
                "placeholder": "fikringizni qoldiring..."
            }),
        }

    def clean_comment(self):
        comment = self.cleaned_data.get("comment", "").strip()

        if not comment:
            raise forms.ValidationError(
                "Izoh bo'sh bo'lishi mumkin emas"
            )

        return comment
