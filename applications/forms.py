from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            'company',
            'role',
            'status',
            'application_link',
            'notes_link',
            'resume_used',
            'experience_notes',
            'strengths',
            'improvements',
            'mistakes',
        ]

        widgets = {
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name'
            }),

            'role': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter role (e.g. Backend Intern)'
            }),

            'status': forms.Select(attrs={
                'class': 'form-select'
            }),

            'resume_used': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Resume version used'
            }),

            'application_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Application link (optional)'
            }),

            'notes_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Notes link (optional)'
            }),

            'experience_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'What happened? How did it go?'
            }),

            'strengths': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'What went well?'
            }),

            'improvements': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'What can be improved?'
            }),

            'mistakes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Mistakes to avoid next time'
            }),
        }