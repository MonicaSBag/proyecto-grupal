from django.shortcuts import render
from .models import Alumno
from .forms import AlumnoForm

def lista_alumnos(request):
    alumnos = Alumno.objects.all()
    return render(request, 'alumno/lista_alumnos.html', {'alumnos': alumnos})

def crear_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            alumnos = Alumno.objects.all()
            return render(request, 'alumno/lista_alumnos.html', {'alumnos': alumnos})
    else:
        form = AlumnoForm()
    return render(request, 'alumno/crear_alumno.html', {'form': form})