cat << 'EOF' > README.md
# Mi Proyecto Django

Aplicación web de lista de tareas desarrollada con Django 5 y Bootstrap 5 en Kali Linux.

## Características
- Autenticación de usuarios (registro, login, logout)
- Tareas aisladas por usuario
- CRUD completo (crear, editar, completar, eliminar)
- Categorías y prioridades (Baja, Media, Alta)
- Fecha límite con alerta de tareas vencidas
- Buscador, filtros y ordenamiento
- Panel de estadísticas

## Instalación local
```bash
git clone https://github.com/carlosrodriguez-lab/mi-proyecto-django.git
cd mi-proyecto-django
python3 -m venv .venv
source .venv/bin/activate
pip install django python-dotenv
cp .env.example .env  # o crea tu propio .env con SECRET_KEY y DEBUG
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
