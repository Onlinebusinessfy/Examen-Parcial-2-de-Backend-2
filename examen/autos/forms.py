from django import forms
from .models import Auto

class FormularioAuto(forms.ModelForm):
    class Meta:
        model = Auto
        fields = ['marca', 'modelo', 'año', 'precio']