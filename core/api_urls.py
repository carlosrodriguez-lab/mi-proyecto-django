from rest_framework.routers import DefaultRouter
from .api_views import CategoriaViewSet, TareaViewSet

router = DefaultRouter()
router.register(r'tareas', TareaViewSet, basename='api-tareas')
router.register(r'categorias', CategoriaViewSet, basename='api-categorias')

urlpatterns = router.urls