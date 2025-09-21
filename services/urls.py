# services/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import ServiceTypeViewSet, ServiceRequestViewSet, QuoteViewSet, BookingViewSet

app_name = "services"  # nom de l'app pour les namespaces

# Création du router DRF
router = DefaultRouter()
router.register(r'service-types', ServiceTypeViewSet)
router.register(r'service-requests', ServiceRequestViewSet)
router.register(r'quotes', QuoteViewSet)
router.register(r'bookings', BookingViewSet)

# Inclusion des routes dans urlpatterns
urlpatterns = [
    path("search/", views.search, name="search"),
    path('', include(router.urls)),
]
