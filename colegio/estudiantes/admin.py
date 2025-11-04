# estudiantes/admin.py
from django.contrib import admin
from .models import Estudiante

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'edad', 'correo')
    search_fields = ('nombre', 'correo')
