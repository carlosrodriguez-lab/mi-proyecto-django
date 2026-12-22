from datetime import date
from django.contrib.auth.models import User
from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    PRIORIDADES = [
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta'),
    ]

    titulo = models.CharField(max_length=100)
    completada = models.BooleanField(default=False)
    creada = models.DateTimeField(auto_now_add=True)
    fecha_limite = models.DateField(null=True, blank=True)
    prioridad = models.CharField(
        max_length=10,
        choices=PRIORIDADES,
        default='media'
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tareas'
    )
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='tareas'
    )

    def __str__(self):
        return self.titulo

    @property
    def esta_vencida(self):
        return (
            not self.completada
            and self.fecha_limite is not None
            and self.fecha_limite < date.today()
        )