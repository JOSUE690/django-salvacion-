from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    edad = models.IntegerField()
    promedio = models.FloatField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"                                                                                                                                                                                                             