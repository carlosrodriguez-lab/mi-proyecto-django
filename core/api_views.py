from datetime import date
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Categoria, Tarea
from .serializers import CategoriaSerializer, TareaSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all().order_by('nombre')
    serializer_class = CategoriaSerializer


class TareaViewSet(viewsets.ModelViewSet):
    serializer_class = TareaSerializer

    def get_queryset(self):
        qs = Tarea.objects.filter(usuario=self.request.user).order_by('-creada')
        params = self.request.query_params

        filtro = params.get('filtro')
        if filtro == 'pendientes':
            qs = qs.filter(completada=False)
        elif filtro == 'completadas':
            qs = qs.filter(completada=True)
        elif filtro == 'vencidas':
            qs = qs.filter(completada=False, fecha_limite__lt=date.today())

        q = params.get('q', '').strip()
        if q:
            qs = qs.filter(Q(titulo__icontains=q))

        prioridad = params.get('prioridad')
        if prioridad:
            qs = qs.filter(prioridad=prioridad)

        orden = params.get('orden')
        if orden in {'creada', '-creada', 'prioridad', 'fecha_limite', 'titulo'}:
            qs = qs.order_by(orden)

        return qs

    @action(detail=True, methods=['post'])
    def completar(self, request, pk=None):
        tarea = self.get_object()
        tarea.completada = not tarea.completada
        tarea.save()
        serializer = self.get_serializer(tarea)
        return Response(serializer.data)