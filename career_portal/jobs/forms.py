from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):

    class Meta:
        model = Application
        fields = ['full_name', 'email', 'phone', 'resume', 'cover_letter']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'resume': forms.FileInput(attrs={'class': 'form-control'}),
            'cover_letter': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if resume.size > 5*1024*1024:
            raise forms.ValidationError("Resume file too large (max 5MB)")
        return resume
