from django.contrib.auth.urls import urlpatterns
from django.db import router
from rest_framework.routers import DefaultRouter

from myapp.views import CarViewSet

router = DefaultRouter()
router.register(r"cars", CarViewSet, basename="car")

urlpatterns = router.urls