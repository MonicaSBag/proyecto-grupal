from django.urls import path
from .views import lista_alumnos, crear_alumno

urlpatterns = [
    path('alumnos/', lista_alumnos, name='lista_alumnos'),
    path('nuevo/', crear_alumno, name='crear_alumno'),
]