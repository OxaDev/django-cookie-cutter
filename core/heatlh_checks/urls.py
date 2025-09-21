from django.urls import include, path
from rest_framework.routers import DefaultRouter

from core.heatlh_checks.views import HealthCheckViewSet

router = DefaultRouter()
router.register(r"celery", HealthCheckViewSet, basename="celery_health_check")

urlpatterns = [
    path("", include(router.urls)),
]
