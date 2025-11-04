from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'correo']
        widgets = {
        'nombre': forms.TextInput(attrs={'placeholder': 'Nombre completo', 'class': 'form-control-custom'}),
        'edad': forms.NumberInput(attrs={'min': 0, 'class': 'form-control-custom'}),
        'correo': forms.EmailInput(attrs={'placeholder': 'ejemplo@dominio.com', 'class': 'form-control-custom'}),
        }


    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if any(char.isdigit() for char in nombre):
            raise forms.ValidationError('El nombre no puede contener números.')
        if nombre == '':
            raise forms.ValidationError('Este campo es obligatorio.')
        return nombre

    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad is None:
            raise forms.ValidationError('Este campo es obligatorio.')
        if edad < 5:
            raise forms.ValidationError('La edad debe ser mayor o igual a 5 años.')
        return edad
