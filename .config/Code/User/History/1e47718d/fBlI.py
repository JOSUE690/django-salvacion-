from django.shortcuts import render
from .models import Estudiante
from django.db.models import Avg, Max, Min

def lista_estudiantes(request):
    # Traemos todos los estudiantes
    estudiantes = Estudiante.objects.all()
    
    # Cálculos estadísticos (tus funciones de agregación)
    estadisticas = Estudiante.objects.aggregate(
        promedio_general=Avg('promedio'),
        nota_maxima=Max('promedio'),
        nota_minima=Min('promedio')
    )
    
    return render(request, 'lista.html', {
        'estudiantes': estudiantes,
        'estadisticas': estadisticas
    })