from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['title', 'content', 'pros', 'cons', 'rating', 'tags', 'is_anonymous']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4}),
            'pros': forms.Textarea(attrs={'rows': 2}),
            'cons': forms.Textarea(attrs={'rows': 2}),
        }