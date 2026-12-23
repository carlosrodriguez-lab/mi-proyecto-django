# Mi Proyecto Django

Aplicación web y API REST de lista de tareas desarrollada con **Django**, **Django REST Framework** y **Bootstrap 5** en Kali Linux.

## Funcionalidades

- Autenticación de usuarios (registro, login y logout).
- Tareas aisladas por usuario.
- CRUD completo: crear, editar, completar/desmarcar y eliminar tareas.
- Categorías y prioridades (`Baja`, `Media`, `Alta`).
- Fecha límite con detección automática de tareas vencidas.
- Buscador, filtros (Todas, Pendientes, Completadas, Vencidas) y ordenamiento.
- Panel de estadísticas.
- API REST segura con DRF y documentación interactiva Swagger/ReDoc.
- Pruebas automáticas con `django.test`.

## Tecnologías

- Python 3.14
- Django 6 / 5.2
- Django REST Framework
- drf-spectacular
- Bootstrap 5
- SQLite3

## Instalación local

```bash
git clone https://github.com/carlosrodriguez-lab/mi-proyecto-django.git
cd mi-proyecto-django
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt