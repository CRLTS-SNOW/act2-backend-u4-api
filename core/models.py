from django.db import models

class Trabajador (models.Model):
    nombre = models.CharField(max_length=100)
    puesto = models.CharField(max_length=50)
    edad = models.IntegerField()

    def __str__(self):
        return self.nombre