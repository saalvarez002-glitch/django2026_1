from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['tarea', 'urgente', 'importante']
        widgets = {
            'tarea': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Escribe la tarea...'
            }),
            'urgente': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'importante': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }