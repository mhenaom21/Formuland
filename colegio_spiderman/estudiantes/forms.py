from django import forms
from .models import Estudiante
import re

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'correo']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre completo'}),
            'edad': forms.NumberInput(attrs={'min': 0}),
            'correo': forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if re.search(r'\d', nombre):
            raise forms.ValidationError("El nombre no puede contener números.")
        if len(nombre) < 2:
            raise forms.ValidationError("Escribe un nombre válido.")
        return nombre

    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad is None:
            raise forms.ValidationError("La edad es requerida.")
        if edad < 5:
            raise forms.ValidationError("La edad debe ser mayor o igual a 5 años.")
        return edad
