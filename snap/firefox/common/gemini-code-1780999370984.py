from django.urls import path
from . import views # Aquí sí debe ir porque está en la misma carpeta

urlpatterns = [
    path('', views.lista_estudiantes, name='lista_estudiantes'),
]