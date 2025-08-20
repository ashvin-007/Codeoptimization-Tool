from django import forms
from .models import *

class codeReviewForm(forms.ModelForm):
    class Meta:
        model = CodeReview
        fields = ['question']
        widgets = {
            'question': forms.Textarea(attrs={'rows': 10, 'cols': 80, 'placeholder': 'Ask your question or paste code to optimize...'})
        }
