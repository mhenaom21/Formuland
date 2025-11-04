from django.shortcuts import render, redirect, get_object_or_404
from .forms import EstudianteForm
from .models import Estudiante

def registrar_estudiante(request):
    if request.method == "POST":
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("exito")
    else:
        form = EstudianteForm()
    return render(request, "estudiantes/formulario.html", {"form": form})

def exito(request):
    return render(request, "estudiantes/exito.html")

# nueva: listar estudiantes
def lista_estudiantes(request):
    alumnos = Estudiante.objects.all().order_by('nombre')
    return render(request, "estudiantes/lista.html", {"alumnos": alumnos})

# nueva: editar
def editar_estudiante(request, pk):
    alumno = get_object_or_404(Estudiante, pk=pk)
    if request.method == "POST":
        form = EstudianteForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = EstudianteForm(instance=alumno)
    return render(request, "estudiantes/editar.html", {"form": form, "alumno": alumno})

# nueva: eliminar con confirmación
def eliminar_estudiante(request, pk):
    alumno = get_object_or_404(Estudiante, pk=pk)
    if request.method == "POST":
        alumno.delete()
        return redirect('lista')
    return render(request, "estudiantes/eliminar.html", {"alumno": alumno})

