from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'project_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'github_link': forms.URLInput(attrs={'class': 'form-control'}),
            'technologies_used': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'concepts_learned': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'challenges_faced': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'learnings': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }