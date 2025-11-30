from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import TrabajadorViewSet

router = DefaultRouter()
router.register(r'trabajadores', TrabajadorViewSet, basename='trabajador')

urlpatterns = router.urls