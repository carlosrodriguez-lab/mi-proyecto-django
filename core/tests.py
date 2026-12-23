from datetime import date, timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import Categoria, Tarea


class TareaModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='karlo', password='password123')
        self.categoria = Categoria.objects.create(nombre='Estudio')

    def test_tarea_vencida(self):
        tarea = Tarea.objects.create(
            titulo='Entrega',
            usuario=self.user,
            fecha_limite=date.today() - timedelta(days=1),
        )
        self.assertTrue(tarea.esta_vencida)

    def test_tarea_no_vencida_si_completada(self):
        tarea = Tarea.objects.create(
            titulo='Entrega',
            usuario=self.user,
            fecha_limite=date.today() - timedelta(days=1),
            completada=True,
        )
        self.assertFalse(tarea.esta_vencida)


class WebViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='karlo', password='password123')

    def test_inicio_requiere_login(self):
        response = self.client.get(reverse('inicio'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_crear_tarea_por_post(self):
        self.client.login(username='karlo', password='password123')
        response = self.client.post(reverse('inicio'), {
            'titulo': 'Estudiar Django',
            'prioridad': 'alta',
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Tarea.objects.count(), 1)
        tarea = Tarea.objects.first()
        self.assertEqual(tarea.titulo, 'Estudiar Django')
        self.assertEqual(tarea.usuario, self.user)


class TareaAPITest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='byron', password='password123')
        self.otro = User.objects.create_user(username='otro', password='password123')
        self.client = APIClient()
        self.client.login(username='byron', password='password123')

        self.tarea_propia = Tarea.objects.create(titulo='Mia', usuario=self.user)
        self.tarea_ajena = Tarea.objects.create(titulo='Ajena', usuario=self.otro)

    def test_api_lista_solo_tareas_del_usuario(self):
        response = self.client.get('/api/tareas/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['titulo'], 'Mia')

    def test_api_crear_tarea_asigna_usuario(self):
        response = self.client.post('/api/tareas/', {
            'titulo': 'Nueva por API',
            'prioridad': 'media',
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['titulo'], 'Nueva por API')
        tarea = Tarea.objects.get(titulo='Nueva por API')
        self.assertEqual(tarea.usuario, self.user)

    def test_api_completar_tarea(self):
        response = self.client.post(f'/api/tareas/{self.tarea_propia.id}/completar/')
        self.assertEqual(response.status_code, 200)
        self.tarea_propia.refresh_from_db()
        self.assertTrue(self.tarea_propia.completada)

    def test_api_no_permite_tocar_tarea_ajena(self):
        response = self.client.post(f'/api/tareas/{self.tarea_ajena.id}/completar/')
        self.assertEqual(response.status_code, 404)