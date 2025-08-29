from django.contrib.auth.urls import urlpatterns
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.authentication import TokenAuthentication
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.routers import DefaultRouter

from .models import Car
from .serializers import CarSerializer
from .permissions import IsOwnerOrReadOnly

class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    # Фильтрация и поиск
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["brand", "year"]
    search_fields = ["brand", "model"]
    ordering_fields = ["year", "brand"]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)