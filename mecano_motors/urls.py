from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers
from services.views import (
    ServiceTypeViewSet,
    ServiceRequestViewSet,
    QuoteViewSet,
    BookingViewSet
)

router = routers.DefaultRouter()
router.register(r'service-types', ServiceTypeViewSet)
router.register(r'service-requests', ServiceRequestViewSet)
router.register(r'quotes', QuoteViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include(("accounts.urls","accounts"), namespace="accounts")),
    path("mechanics/", include(("mechanics.urls","mechanics"), namespace="mechanics")),
    path("services/", include(("services.urls","services"), namespace="services")),
    path("messages/", include(("messaging.urls","messaging"), namespace="messaging")),
    path("reviews/", include(("reviews.urls","reviews"), namespace="reviews")),
    path("shop/", include(("marketplace.urls","marketplace"), namespace="marketplace")),
    path("payments/", include(("payments.urls","payments"), namespace="payments")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
