from rest_framework import serializers
from .models import Categoria, Tarea


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class TareaSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    esta_vencida = serializers.BooleanField(read_only=True)

    class Meta:
        model = Tarea
        fields = [
            'id',
            'titulo',
            'completada',
            'creada',
            'fecha_limite',
            'prioridad',
            'categoria',
            'categoria_nombre',
            'esta_vencida',
        ]
        read_only_fields = ['id', 'creada', 'esta_vencida']

    def create(self, validated_data):
        validated_data['usuario'] = self.context['request'].user
        return super().create(validated_data)