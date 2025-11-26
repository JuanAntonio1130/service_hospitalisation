from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'salles', views.SalleViewSet)
router.register(r'lits', views.LitViewSet)
router.register(r'hospitalisations', views.HospitalisationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

