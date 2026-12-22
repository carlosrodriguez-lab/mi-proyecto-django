from django.contrib import admin
from .models import Categoria, Tarea


@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'completada',
        'prioridad',
        'fecha_limite',
        'categoria',
        'usuario',
        'creada',
    )
    list_filter = ('completada', 'prioridad', 'categoria', 'usuario')


admin.site.register(Categoria)