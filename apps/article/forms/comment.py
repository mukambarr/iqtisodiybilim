from django import forms
from ..models.comment import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['rate', 'comment']
        widgets = {
            'rate': forms.Select(attrs={
                'class': 'cf-select',
                'required': True,
            }),
            'comment': forms.Textarea(attrs={
                'class': 'cf-textarea',
                'placeholder': "Fikringizni qoldiring...",
                'required': True,
            })
        }
