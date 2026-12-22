from django.contrib import admin
from .models import Tarea, Categoria

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'completada', 'categoria', 'usuario', 'creada')
    list_filter = ('completada', 'categoria', 'usuario')

admin.site.register(Categoria)