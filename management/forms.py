"""Django construit les formulaires à partir des champs des modèles."""

from django import forms
from .models import Project, Task


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        # Ce sont les champs que l'utilisateur peut remplir.
        fields = ['name', 'description', 'division', 'manager', 'status', 'start_date', 'deadline']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            # Le navigateur attend les dates au format année-mois-jour.
            'start_date': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
            'deadline': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
        }


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['project', 'title', 'description', 'assigned_to', 'status', 'priority', 'deadline']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'deadline': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
        }
