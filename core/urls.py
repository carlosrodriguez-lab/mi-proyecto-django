from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('completar/<int:pk>/', views.completar_tarea, name='completar_tarea'),
    path('eliminar/<int:pk>/', views.eliminar_tarea, name='eliminar_tarea'),
    path('editar/<int:pk>/', views.editar_tarea, name='editar_tarea'),
    path('registro/', views.registro, name='registro'),
]