from django.contrib import admin
from django.urls import path
from estudiantes import views as estudiantes_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', estudiantes_views.registrar_estudiante, name='registrar'),
    path('exito/', estudiantes_views.exito, name='exito'),
    path('lista/', estudiantes_views.lista_estudiantes, name='lista'),
    path('editar/<int:pk>/', estudiantes_views.editar_estudiante, name='editar'),
    path('eliminar/<int:pk>/', estudiantes_views.eliminar_estudiante, name='eliminar'),
]
