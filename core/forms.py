from django import forms
from .models import *

class codeReviewForm(forms.ModelForm):
    class Meta:
        model = CodeReview
        fields = ['question']
        widgets = {
           'question': forms.Textarea(attrs={
                'rows': 12,
                'class': 'form-control code-input bg-dark text-light border rounded-3',
                'placeholder': '💡 Paste your code or ask a question for optimization...'
            })}
        labels = {
            'question': ''
        }


